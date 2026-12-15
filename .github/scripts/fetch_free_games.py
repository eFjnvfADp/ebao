#!/usr/bin/env python3
"""Fetch Epic weekly free-games promotions into free-games.json.

Mirrors the Ebao app's EpicApi.promotions(country) request exactly:
  GET https://store-site-backend-static-ipv4.ak.epicgames.com/freeGamesPromotions
      ?locale=<locale>&country=<country>&allowCountries=<country>
The app derives locale from its UI language (zh-CN / zh-Hant / ja / ru /
en-US) and country from the account region (default US). This repository
publishes one canonical snapshot, so it uses the app defaults:
locale=zh-CN, country=US. EPIC_LOCALE / EPIC_COUNTRY can override them
for manual testing, but the scheduled workflow does not.

Output format (free-games.json):
  {
    "fetchedAt": <epoch milliseconds of the successful fetch>,
    "locale": "zh-CN",
    "country": "US",
    "promotions": <raw Epic freeGamesPromotions JSON, unmodified>
  }
The app can hand `promotions` to the same parsing code it uses for a
direct Epic response (data.Catalog.searchStore.elements[].promotions...).

The workflow polls every 15 minutes so a game change / mystery reveal
lands in the repo within ~15 minutes, but this script only rewrites
the file when the promotions content actually changed (fetchedAt is
not refreshed on a no-change poll, so no commit is produced). One
exception: if a promotion start/end boundary has passed since the
stored fetchedAt, the file is rewritten even for identical content,
because the app treats a snapshot straddling a boundary as stale and
would otherwise fall back to direct Epic forever.

Standard library only; no credentials involved (public endpoint).
"""
import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ENDPOINT = (
    "https://store-site-backend-static-ipv4.ak.epicgames.com"
    "/freeGamesPromotions"
)


def fetch(locale, country, attempts=3):
    query = urllib.parse.urlencode(
        {"locale": locale, "country": country, "allowCountries": country}
    )
    url = ENDPOINT + "?" + query
    last_error = None
    for attempt in range(1, attempts + 1):
        request = urllib.request.Request(url, method="GET")
        request.add_header("Accept", "application/json")
        # Same identification style as the app's EpicApi.request().
        request.add_header("User-Agent", "Ebao/0.31 (free-games fetcher)")
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                body = response.read()
            return json.loads(body.decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(5 * attempt)
    raise SystemExit(f"Epic promotions fetch failed after {attempts} tries: {last_error}")


def validate(promotions):
    """Refuse to overwrite good data with a malformed/empty response.

    Mirrors the shape EpicApi.promotions() dereferences unconditionally:
    data.Catalog.searchStore.elements (a list). Also require at least one
    element to carry a promotions object, so an upstream shape change or
    an empty catalogue fails loudly instead of publishing junk.
    """
    try:
        elements = promotions["data"]["Catalog"]["searchStore"]["elements"]
    except (KeyError, TypeError) as exc:
        raise SystemExit(f"Unexpected Epic response shape, missing {exc}")
    if not isinstance(elements, list) or not elements:
        raise SystemExit("Unexpected Epic response: elements is not a non-empty list")
    if not any(isinstance(el, dict) and el.get("promotions") for el in elements):
        raise SystemExit("Unexpected Epic response: no element carries promotions")
    return elements


def summarize(elements, now_ms):
    """Human-readable one-liner per currently/upcoming free offer, for logs."""
    lines = []
    for el in elements:
        if not isinstance(el, dict):
            continue
        promos = el.get("promotions") or {}
        for key, label in (
            ("promotionalOffers", "current"),
            ("upcomingPromotionalOffers", "upcoming"),
        ):
            for group in promos.get(key) or []:
                for offer in (group or {}).get("promotionalOffers") or []:
                    discount = (offer.get("discountSetting") or {}).get(
                        "discountPercentage"
                    )
                    if discount != 0:
                        continue
                    lines.append(
                        f"{label}: {el.get('title')} "
                        f"({offer.get('startDate')} -> {offer.get('endDate')})"
                    )
    return lines


def parse_iso_ms(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        dt = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return int(dt.timestamp() * 1000)


def boundary_crossed(elements, fetched_at, now_ms):
    """True when a free offer started/ended in (fetched_at, now_ms]."""
    for el in elements:
        if not isinstance(el, dict):
            continue
        promos = el.get("promotions") or {}
        for key in ("promotionalOffers", "upcomingPromotionalOffers"):
            for group in promos.get(key) or []:
                for offer in (group or {}).get("promotionalOffers") or []:
                    discount = (offer.get("discountSetting") or {}).get(
                        "discountPercentage"
                    )
                    if discount != 0:
                        continue
                    for field in ("startDate", "endDate"):
                        boundary = parse_iso_ms(offer.get(field))
                        if boundary is not None and fetched_at < boundary <= now_ms:
                            return True
    return False


def load_existing(output):
    try:
        with open(output, encoding="utf-8") as fh:
            existing = json.load(fh)
        return existing if isinstance(existing, dict) else None
    except (OSError, ValueError):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "..", "free-games.json"
        ),
        help="where to write free-games.json (default: repository root)",
    )
    parser.add_argument("--locale", default=os.environ.get("EPIC_LOCALE", "zh-CN"))
    parser.add_argument("--country", default=os.environ.get("EPIC_COUNTRY", "US"))
    args = parser.parse_args()

    locale = args.locale.strip()
    country = args.country.strip().upper()
    if len(country) != 2 or not country.isalpha():
        raise SystemExit(f"Invalid country code: {args.country!r}")

    promotions = fetch(locale, country)
    elements = validate(promotions)
    fetched_at = int(time.time() * 1000)
    output = os.path.abspath(args.output)

    existing = load_existing(output)
    if (
        existing is not None
        and existing.get("locale") == locale
        and existing.get("country") == country
        and existing.get("promotions") == promotions
    ):
        old_fetched_at = existing.get("fetchedAt")
        if not (
            isinstance(old_fetched_at, (int, float))
            and boundary_crossed(elements, old_fetched_at, fetched_at)
        ):
            print(f"unchanged: promotions identical to {output}, "
                  "not rewriting (fetchedAt kept)")
            for line in summarize(elements, fetched_at):
                print(" ", line)
            return 0
        print("content unchanged but a promotion boundary passed since "
              "fetchedAt; refreshing fetchedAt")

    payload = {
        "fetchedAt": fetched_at,
        "locale": locale,
        "country": country,
        "promotions": promotions,
    }
    os.makedirs(os.path.dirname(output), exist_ok=True)
    tmp = output + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")
    os.replace(tmp, output)

    print(f"wrote {output} ({os.path.getsize(output)} bytes)")
    print(f"fetchedAt={fetched_at} locale={locale} country={country} "
          f"elements={len(elements)}")
    for line in summarize(elements, fetched_at):
        print(" ", line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
