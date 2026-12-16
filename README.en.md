<p align="center"><a href="README.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.en.md">English</a> | <a href="README.ja.md">日本語</a> | <a href="README.ru.md">Русский</a></p>

<p align="center">
  <img src="assets/icon.png" width="128" alt="E宝 icon">
</p>

<h1 align="center">E宝 · Epic Account Manager</h1>

<p align="center">E宝 is built for claiming Epic's free games. Keep multiple Epic accounts in one app, each with its own login session. Switch with a tap, and see this week's free games and every account's claim status at a glance.</p>

<p align="center"><a href="https://ebao-stats.ebao-app.workers.dev/public"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Febao-stats.ebao-app.workers.dev%2Fpublic&query=%24.total&label=installs&color=0078F2" alt="installs"></a> <a href="https://github.com/eFjnvfADp/ebao/releases"><img src="https://ebao-stats.ebao-app.workers.dev/downloads.svg?label=downloads" alt="downloads"></a> <a href="https://ebao-stats.ebao-app.workers.dev/public"><img src="https://ebao-stats.ebao-app.workers.dev/views.svg?label=views&v=3" alt="views"></a></p>

![E宝 home screen](assets/detail-home-en.png)

![E宝 feature overview](assets/detail-features-en.png)

![E宝 more screens](assets/detail-more-en.png)

## Features

- **Separate login space for each account**: Every account has its own login session. Switch with a tap — no repeated sign-outs and sign-ins, and accounts never get mixed up.
- **Claim status at a glance**: Each account shows Claimed / Not claimed / Not available in region, with four filters and counts for each.
- **Free games carousel**: This week's free games and upcoming mystery games are shown in a carousel, with countdowns to when they start and end.
- **Automatic detection**: The account note is filled in automatically with the login email, and the account region is detected automatically and shown by its Chinese name.
- **Manual claiming**: Tap an account card to go straight to that account's store home page, and confirm the claim yourself. **There is no automatic claiming.**
- **Long-press menu**: Long-press an account card to re-authorize, move it up or down, edit its note and region, or delete the account.
- **Multiple languages**: Five languages — 简体中文, 繁體中文, English, 日本語, and Русский — with an option to follow the system language. The store pages switch language in sync.
- **Proxy settings**: Enter your own SOCKS5 / HTTP proxy. Authorization, the store, and status checks all go through the proxy, with a connection test included. The configuration is stored only on your device.
- **Beginner guide**: A step-by-step highlighted walkthrough on first launch, which you can replay anytime from Settings.
- **In-app updates**: Checks for a new version on launch, or check manually from the About page, then download and install within the app.
- **Claim one by one**: When some accounts haven't claimed yet, a "Claim one by one" button appears on the home screen. It walks you through each unclaimed account's store in order — claim manually, tap "Next unclaimed", and continue without hunting through the list.
- **Multiple free games**: When two games are free in the same week, the carousel shows each one with numbering, claim status is checked per game and combined, and the card detail names which game is unclaimed or region-blocked.
- **Game library**: "Game Library" on the home screen opens an account list; tap any account to view its library (separate launcher authorization, or via transaction history), with search and sorting.
- **Account health check**: One tap on the home screen checks every account's login session; tap an expired account to re-authorize it.
- **Mystery game alerts & unclaimed reminders**: Starting 1 hour before a mystery game is revealed, the app checks frequently and notifies you as soon as the real title appears; if accounts still haven't claimed before the weekly deadline, you'll get an advance reminder (lead time selectable).
- **Encrypted backup & restore**: Export a backup file encrypted with your own password (accounts, login credentials, settings, and proxy) from Settings, and import it on a new phone to restore everything. A forgotten password cannot be recovered, and manually logged-in accounts need to sign in again after restore.
- **Home screen widgets**: Four styles (text, cover art, and dual-game at 4×2, plus a small 2×2) showing this week's free game, countdown, and unclaimed count. Add them in one tap from Settings → Widgets.
- **Floating gradient header**: Page headers float with a gradient fade as content scrolls underneath; no scrollbars anywhere in the app.
- **Help & feedback**: Built-in FAQ and feedback channels (community group, release channel, GitHub Issues) on the About page, along with the user agreement, privacy policy, and the two information lists.
- **Game details**: Tap the home carousel to see cover art, original price, release info, genres, and free-period times.
- **Direct loading**: Free-game data is fetched directly from Epic's official API; the home screen shows the last cache first and refreshes in the background without blocking the account list.
- **Token keepalive**: Authorization tokens renew automatically in the background; expired accounts can usually recover from the signed-in session without a password. Allow background activity/auto-start for E宝.
- **Diagnostic log**: Double-tap “Epic Account Manager” on the About page; contains no tokens, passwords, or full emails, and can be copied or exported.
- **Liquid-glass UI**: Deep blue-purple gradient with frosted-glass cards and capsule buttons.
- **Major-update notice**: Major releases show a “Major update” badge and a dedicated notes section in the update dialog.
- **Account data stays local**: No cookies, tokens, or account data are uploaded. There is also anonymous install statistics (a random ID plus the version number, can be turned off in Settings), with no account, email, or device information.

## Download & Install

1. Go to this repository's [Releases](https://github.com/eFjnvfADp/ebao/releases) page and download the latest APK.
2. Install it on your phone. Requires **Android 8.0 or later**.
3. To update, simply install over the existing app. Your accounts and login sessions are kept — no need to uninstall first.

> If the system warns about an "unknown source," allow your browser or file manager to install apps in system settings, then try again.

## How to Use

### First launch

On first launch you'll see the User Agreement & Privacy Policy. Scroll to the bottom, wait 3 seconds, then tap "Agree and continue" to enter the app. Tapping "Disagree" exits immediately. The agreement, privacy policy, personal information collection list, and third-party sharing list can be re-read anytime from the About page, and won't pop up again after updates. About 1 second after agreeing, a step-by-step highlighted beginner guide appears (skippable); replay it anytime from Settings → Beginner Guide.

### Adding an account

1. Tap "+ Add Account" at the bottom of the home screen to go straight to the authorization login page.
2. On Epic's official authorization page, sign in to the account you want to add and confirm. The official page will show **Fortnite** — that's the name of the authorization client. You're still signing in to your own Epic account, so this is expected.
3. Once authorization succeeds, you're returned to the list automatically. The note is filled in with the login email, and the region is detected automatically.

> If the authorization page won't load or you can't add an account, turn on a VPN or game accelerator proxy and try again, or enter your own proxy under Settings → Proxy Settings.

Adding the same account again won't create a duplicate. If you go back midway through authorization, the unfinished account won't stay in the list.

### Checking claim status

- The carousel at the top of the home screen shows this week's free games and upcoming mystery games, with countdowns.
- Below "My Accounts" are four filters: **All / Claimed / Not claimed / Not available in region**, each with a count. Tap one to filter.
- Status refreshes automatically when you enter the home screen and when you return from an account page.

### Entering an account to claim manually

1. Tap any account card to enter that account's store home page. The login session is kept automatically.
2. Find this week's free game in the store, claim it yourself, and confirm checkout (the total should be 0).
3. Return to the list and refresh — the status should now show "Claimed."

Check which account you're in before claiming, so you don't claim on the wrong one. E宝 never claims any game for you automatically.

### Long-press menu

Long-press an account card to open the menu:

- **Re-authorize**: Run through authorization again when the login session has expired.
- **Move up / Move down**: Change the order of accounts.
- **Edit note / region**: The note is filled in with the email by default, but you can change it to your own label (it won't be overwritten automatically after that). The region is detected automatically by default, but you can also set it manually.
- **Delete account**: Deletes the account and its local login session. Your Epic account itself is not affected.

### Settings

Tap "Settings" in the top-right corner of the home screen:

- **Language**: Follow the system language or manually choose one of the five languages. Your choice takes effect immediately, and the store pages switch language in sync.
- **Beginner Guide**: Replay the step-by-step highlighted guide.
- **Proxy Settings**: Enter your own SOCKS5 / HTTP proxy (address, port, username, password). Tap "Test Connection" first to make sure it works, then turn on the switch. Once enabled, the authorization page, store pages, status checks, and updates all go through the proxy; turn it off to return to a direct connection. The configuration is stored only on your device, with the password encrypted. Note: with a proxy that requires a username and password, the web pages may not load — a passwordless proxy or one with IP allowlisting is recommended.
- **Mystery game alerts / Unclaimed reminder**: Switches and reminder lead time (6 / 12 / 24 / 48 hours).
- **Anonymous statistics**: Switch; turning it off stops reporting the random ID and version number.
- **Backup & restore**: Export / import a password-encrypted backup file to restore all accounts and settings on a new phone.
- **Widgets**: Add any of the four widget styles to your home screen in one tap, with placed counts shown.

### Checking for updates

- The app checks once automatically on cold start, and prompts you if a new version is available.
- You can also check manually via "About" in the top-right corner of the home screen → "Check for Updates."
- Tap "Update Now" to download within the app and launch the installer. Installing over the existing app keeps all your data. The first update may require allowing "Install unknown apps."

## FAQ

**The authorization page won't load / adding an account fails?**
This is usually a network issue. Turn on a VPN or game accelerator proxy and try again, or enter your own proxy under Settings → Proxy Settings and test the connection.

**Why does the authorization page show Fortnite?**
E宝 uses Epic's official device authorization, and the authorization client is named Fortnite, which is why the official page shows it that way. You're signing in to and authorizing your own Epic account. E宝 never sees or stores your Epic password.

**What does "Not available in region" mean?**
This week's free game can't be claimed in that account's region (for example, some games are restricted in certain regions). The card details also show whether the account already owns the game. Use an account in another region to claim it normally.

**Checkout says "This product is unavailable in your region"?**
Epic checkout looks at both the account region and the region of your current network IP. Even if the account region is eligible, you'll be blocked if your network IP is in a restricted region. Switch to a network exit in an unrestricted region (a VPN or accelerator node) and try again. Accounts that have already claimed don't need to check out again.

**Does the login session expire?**
The authorization token renews automatically, so normal use doesn't require signing in repeatedly. If a card says you need to sign in again, long-press the card and tap "Re-authorize." If entering an account says the login session is incomplete, tap "Manual Login" to sign in once, and you'll stay signed in after that.

**What if I get a new phone?**
Export an encrypted backup from Settings → Backup & restore on the old phone, then install E宝 on the new phone, import the file, and enter your password to restore accounts and settings. Manually logged-in accounts need to sign in once more after restore. Without a backup, just add and authorize each account again — the games in your Epic accounts are unaffected.

## Data & Privacy

- E宝 **does not upload any of your cookies, tokens, or account data**; account data is stored only on your device.
- **Anonymous install statistics**: To count installs and version distribution, the app reports a randomly generated ID and the current version number. It includes no account, email, device information, or anything else that could identify you. If you would rather not take part, you can turn it off in Settings.
- Login sessions (cookies) are stored only on your device, in each account's own separate space. Authorization tokens are encrypted with the system keystore (Android Keystore) and stored on your device. E宝 never sees or stores your Epic password.
- Network requests go to Epic's official domains (login, store, status checks), the self-hosted update and anonymous install statistics service (Cloudflare; statistics are random ID and version number only), and GitHub (update-info fallback channel and update package downloads). It connects to no other servers. Any proxy in Proxy Settings is your own, and its configuration is stored only on your device.
- Uninstalling the app deletes all local data.

- Full text of the user agreement and privacy policy: [docs/privacy.md](docs/privacy.md) (Simplified Chinese), plus the [personal information collection list](docs/personal-info-collection.md) and [third-party sharing list](docs/third-party-sharing.md); also viewable in the app under About.
## Risks

- Using multiple Epic accounts may violate Epic's Terms of Service, and your accounts could be restricted or banned. Assess the risk yourself; you bear the consequences.
- If your phone is lost or unlocked by someone else, your local login sessions could be misused. Setting a lock screen password is recommended.
- Authorization tokens are valid long-term, and leaking one is equivalent to leaking your login credentials. Don't share the app's data with anyone.
- If your account region doesn't match your network IP region, checkout or changing your region may be blocked by Epic.
- E宝 is not an official Epic app, and changes to Epic's interfaces may cause some features to stop working.

## Channel & Community

- Release channel: https://t.me/jieximy
- Community group: http://t.me/jieximy1
- Report issues: https://github.com/eFjnvfADp/ebao/issues (also reachable in the app via About → Help & feedback)
- Author: 桀翕

## Disclaimer

E宝 is an unofficial third-party tool and is not affiliated with Epic Games in any way. Epic, Epic Games Store, and Fortnite are trademarks of Epic Games, Inc. You bear full responsibility for any consequences arising from using this software.
