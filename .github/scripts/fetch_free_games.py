#!/usr/bin/env python3
"""Fetch Epic weekly free-games promotions into free-games.json, on schedule.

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

Scheduling (no constant polling): the workflow wakes hourly; this
script reads the promotion start/end boundaries from the existing
free-games.json and derives fetch points from them:
  - every free-offer start/end boundary: fetch 1 minute after it
    (e.g. starts Jan 1 00:00, ends 23:59 -> fetch at 00:01, and the
    end boundary likewise; a weekly handover shares one boundary);
  - a mystery game's start S: also fetch at S-60min and S-5min to
    catch Epic swapping in the real title early, then S+1min.
If the next fetch point is within 65 minutes, sleep until it, fetch,
then re-plan from the fresh data (one run can cover S-60, S-5, S+1).
If it is further away, exit immediately without contacting Epic.
An overdue point the stored fetchedAt predates is fetched at once
(cron delay tolerance). No usable snapshot / no future boundary at
all means fetch immediately to learn the next boundary.

A fetch only rewrites the file when the promotions content changed
(fetchedAt is not refreshed on a no-change fetch, so no commit is
produced), except when a boundary has passed since fetchedAt: then
the file is rewritten even for identical content, because the app
treats a snapshot straddling a boundary as stale. With --commit
(the workflow), each rewrite is committed and pushed immediately,
so a mystery reveal caught at S-60 is published at S-60, not after
the run finishes at S+1.

Standard library only; no credentials involved (public endpoint).
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ENDPOINT = (
    "https://store-site-backend-static-ipv4.ak.epicgames.com"
    "/freeGamesPromotions"
)
MIN_MS = 60_000
# Wake hourly; a fetch point this far ahead is worth sleeping for.
# 65 (not 60) so a wake at :57 still covers a point at next :00
# (mystery S-60) plus a few minutes of cron delay.
SLEEP_WINDOW_MS = 65 * MIN_MS
# Hard cap on one run's sleeping+fetching (S-60 .. S+1 is 61 min).
MAX_RUN_MS = 130 * MIN_MS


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


def elements_of(promotions):
    try:
        elements = promotions["data"]["Catalog"]["searchStore"]["elements"]
    except (KeyError, TypeError):
        return None
    return elements if isinstance(elements, list) else None


def free_offers(elements):
    """Yield (element, kind, start_ms, end_ms) for discount-0 offers."""
    for el in elements or []:
        if not isinstance(el, dict):
            continue
        promos = el.get("promotions") or {}
        for key, kind in (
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
                    yield (
                        el,
                        kind,
                        parse_iso_ms(offer.get("startDate")),
                        parse_iso_ms(offer.get("endDate")),
                    )


def is_mystery(el):
    """Structural mystery-placeholder test, same idea as the app:
    empty productSlug (Epic hides the real product) or a mystery
    title. VaultClosed art alone is not proof (real games carry it)."""
    slug = el.get("productSlug")
    if not slug:  # None, "", or []
        return True
    title = (el.get("title") or "").lower()
    return "mystery" in title or "神秘" in title or "ミステリー" in title


def fetch_points(elements):
    """Sorted [(epoch_ms, reason)] fetch points derived from boundaries."""
    points = {}
    for el, kind, start, end in free_offers(elements):
        title = el.get("title") or "?"
        if start is not None:
            points[start + MIN_MS] = f"start+1m {title}"
            if kind == "upcoming" and is_mystery(el):
                points[start - 60 * MIN_MS] = f"mystery reveal check S-60m {title}"
                points[start - 5 * MIN_MS] = f"mystery reveal check S-5m {title}"
        if end is not None:
            # A handover end usually equals the next start; the
            # start+1m point already covers it, keep one point.
            points.setdefault(end + MIN_MS, f"end+1m {title}")
    return sorted(points.items())


def decide(now_ms, fetched_at, points, done):
    """Next action: ("fetch_now"|"sleep_until"|"exit", point_ms, reason).

    done: fetch points already fetched in this run (a no-change fetch
    does not refresh fetchedAt, so without this an overdue point
    would retrigger forever)."""
    pending = [(p, r) for p, r in points if p not in done]
    if not pending:
        return ("exit", None, "no fetch points")
    # Overdue point the snapshot predates: fetch immediately.
    overdue = [(p, r) for p, r in pending
               if p <= now_ms and (fetched_at is None or fetched_at < p)]
    if overdue:
        p, r = overdue[-1]
        return ("fetch_now", p, f"overdue: {r}")
    future = [(p, r) for p, r in pending if p > now_ms]
    if not future:
        # Every boundary is past and already fetched after: the
        # snapshot cannot tell us the next boundary, refresh once.
        return ("fetch_now", None, "no future boundary in snapshot")
    p, r = future[0]
    if p - now_ms <= SLEEP_WINDOW_MS:
        return ("sleep_until", p, r)
    return ("exit", p, r)


def summarize(elements):
    """Human-readable one-liner per currently/upcoming free offer, for logs."""
    lines = []
    for el, kind, start, end in free_offers(elements):
        fmt = lambda ms: (
            datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc)
            .isoformat() if ms else "?"
        )
        lines.append(f"{kind}: {el.get('title')} ({fmt(start)} -> {fmt(end)})")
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
    for _el, _kind, start, end in free_offers(elements):
        for boundary in (start, end):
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


def fmt_ms(ms):
    return datetime.datetime.fromtimestamp(
        ms / 1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git_commit_push(output, branch):
    """Commit+push the data file if it changed; retry with rebase."""
    repo_dir = os.path.dirname(os.path.abspath(output)) or "."
    rel = os.path.relpath(os.path.abspath(output), repo_dir)

    def git(*argv, check=True):
        return subprocess.run(
            ["git", "-C", repo_dir, *argv],
            check=check, capture_output=True, text=True)

    git("config", "user.name", "github-actions[bot]")
    git("config", "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com")
    git("add", rel)
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        print("commit: no change, skipped")
        return
    git("commit", "-m", "更新本周免费游戏数据")
    for attempt in (1, 2, 3):
        if git("push", "origin", f"HEAD:{branch}",
               check=False).returncode == 0:
            print(f"commit: pushed (attempt {attempt})")
            return
        print("commit: push rejected, rebasing and retrying")
        git("fetch", "origin", branch)
        if git("rebase", f"origin/{branch}", check=False).returncode != 0:
            # free-games.json conflict: keep the data just fetched
            # (in a rebase, --theirs is the commit being replayed).
            git("checkout", "--theirs", rel)
            git("add", rel)
            env = dict(os.environ, GIT_EDITOR="true")
            subprocess.run(["git", "-C", repo_dir, "rebase", "--continue"],
                           check=True, env=env,
                           capture_output=True, text=True)
        time.sleep(attempt * 5)
    raise SystemExit("commit: push failed after 3 attempts")


def fetch_and_maybe_write(output, locale, country, commit_branch):
    """One Epic fetch; write (+commit) only on content change.
    Returns True if the file was rewritten."""
    promotions = fetch(locale, country)
    elements = validate(promotions)
    fetched_at = int(time.time() * 1000)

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
            print("unchanged: promotions identical, not rewriting "
                  "(fetchedAt kept)")
            for line in summarize(elements):
                print(" ", line)
            return False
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
    print(f"wrote {output} ({os.path.getsize(output)} bytes) "
          f"fetchedAt={fetched_at}")
    for line in summarize(elements):
        print(" ", line)
    if commit_branch:
        git_commit_push(output, commit_branch)
    return True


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
    parser.add_argument("--force", action="store_true",
                        help="fetch immediately regardless of schedule")
    parser.add_argument("--commit", metavar="BRANCH",
                        help="git commit+push after each rewrite (workflow)")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the schedule decision, do not sleep/fetch")
    parser.add_argument("--now-ms", type=int,
                        help="pretend it is this epoch ms (schedule tests)")
    args = parser.parse_args()

    locale = args.locale.strip()
    country = args.country.strip().upper()
    if len(country) != 2 or not country.isalpha():
        raise SystemExit(f"Invalid country code: {args.country!r}")
    output = os.path.abspath(args.output)

    if args.force and not args.dry_run:
        fetch_and_maybe_write(output, locale, country, args.commit)
        return 0

    run_start = int(time.time() * 1000)
    done = set()
    stale_refreshed = False
    while True:
        now = args.now_ms if args.now_ms else int(time.time() * 1000)
        existing = load_existing(output)
        elements = elements_of(existing.get("promotions")) if existing else None
        fetched_at = existing.get("fetchedAt") if existing else None
        if not isinstance(fetched_at, (int, float)):
            fetched_at = None

        if elements is None:
            action, point, reason = "fetch_now", None, "no usable snapshot"
        else:
            points = fetch_points(elements)
            action, point, reason = decide(now, fetched_at, points, done)
            if action == "fetch_now" and point is None and stale_refreshed:
                action, reason = "exit", "still no future boundary after refresh"

        print(f"now={fmt_ms(now)} decision={action} "
              f"point={fmt_ms(point) if point else '-'} ({reason})")
        if args.dry_run:
            return 0
        if action == "exit":
            print("next fetch point is beyond the sleep window; "
                  "exiting without contacting Epic")
            return 0
        if action == "sleep_until":
            wait_s = max(0.0, (point - int(time.time() * 1000)) / 1000)
            if int(time.time() * 1000) - run_start + wait_s * 1000 > MAX_RUN_MS:
                print("run time cap reached; next hourly wake will catch up")
                return 0
            print(f"sleeping {wait_s:.0f}s until {fmt_ms(point)}")
            time.sleep(wait_s)
            now = int(time.time() * 1000)

        # fetch_now, or just woke at the point.
        fetch_and_maybe_write(output, locale, country, args.commit)
        fetched_now = int(time.time() * 1000)
        if point is not None:
            done.add(point)
        # One fetch also covers every earlier point.
        if elements:
            for p, _r in fetch_points(elements):
                if p <= fetched_now:
                    done.add(p)
        if point is None:
            stale_refreshed = True
        if fetched_now - run_start > MAX_RUN_MS:
            print("run time cap reached; next hourly wake will catch up")
            return 0
        # Loop: re-plan from the fresh snapshot (e.g. S-60 -> S-5 -> S+1).


if __name__ == "__main__":
    sys.exit(main())
