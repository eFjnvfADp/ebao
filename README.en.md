<p align="center"><a href="README.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.en.md">English</a> | <a href="README.ja.md">日本語</a> | <a href="README.ru.md">Русский</a></p>

<p align="center">
  <img src="assets/icon.png" width="128" alt="E宝 icon">
</p>

<h1 align="center">E宝 · Epic Account Manager</h1>

<p align="center">E宝 is built for claiming Epic's free games. Keep multiple Epic accounts in one app, each with its own login session. Switch with a tap, and see this week's free games and every account's claim status at a glance.</p>

<p align="center"><a href="https://ebao-stats.ebao-app.workers.dev/public"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Febao-stats.ebao-app.workers.dev%2Fpublic&query=%24.total&label=installs&color=0078F2" alt="installs"></a> <a href="https://github.com/eFjnvfADp/ebao/releases"><img src="https://img.shields.io/github/downloads/eFjnvfADp/ebao/total?label=downloads&color=0078F2" alt="downloads"></a> <a href="https://ebao-stats.ebao-app.workers.dev/public"><img src="https://ebao-stats.ebao-app.workers.dev/ghviews.svg?label=views%20%2814d%29" alt="views (14d)"></a></p>

![E宝 home screen](assets/detail-home.png)

![E宝 feature overview](assets/detail-features.png)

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
- **In-app updates**: Checks GitHub for the latest version on launch, or check manually from the About page, then download and install within the app.
- **Account data stays local**: No cookies, tokens, or account data are uploaded. There is also anonymous install statistics (a random ID plus the version number, can be turned off in Settings), with no account, email, or device information.

## Download & Install

1. Go to this repository's [Releases](https://github.com/eFjnvfADp/ebao/releases) page and download the latest APK.
2. Install it on your phone. Requires **Android 8.0 or later**.
3. To update, simply install over the existing app. Your accounts and login sessions are kept — no need to uninstall first.

> If the system warns about an "unknown source," allow your browser or file manager to install apps in system settings, then try again.

## How to Use

### First launch

The first time you open the app after installing, you'll see the user notice. Scroll to the bottom, wait 3 seconds, then tap "I have read and agree" to enter the app. Tapping "Disagree" exits the app immediately. You can view the notice again anytime from the About page, and it won't pop up again after updates. About 1 second after you agree, the beginner guide appears, walking through the main features step by step with highlights. You can skip it, and replay it later from Settings → Beginner Guide.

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
Account data is stored only on your device and doesn't sync with your account. On the new phone, install E宝 again and add and authorize each account. The games in your Epic accounts are not affected.

## Data & Privacy

- E宝 **does not upload any of your cookies, tokens, or account data**; account data is stored only on your device.
- **Anonymous install statistics**: To count installs and version distribution, the app reports a randomly generated ID and the current version number. It includes no account, email, device information, or anything else that could identify you. If you would rather not take part, you can turn it off in Settings.
- Login sessions (cookies) are stored only on your device, in each account's own separate space. Authorization tokens are encrypted with the system keystore (Android Keystore) and stored on your device. E宝 never sees or stores your Epic password.
- Network requests go to Epic's official domains (login, store, status checks), GitHub (checking for updates and downloading update packages), and the anonymous install statistics service (random ID and version number only). It connects to no other servers. Any proxy in Proxy Settings is your own, and its configuration is stored only on your device.
- Uninstalling the app deletes all local data.

## Risks

- Using multiple Epic accounts may violate Epic's Terms of Service, and your accounts could be restricted or banned. Assess the risk yourself; you bear the consequences.
- If your phone is lost or unlocked by someone else, your local login sessions could be misused. Setting a lock screen password is recommended.
- Authorization tokens are valid long-term, and leaking one is equivalent to leaking your login credentials. Don't share the app's data with anyone.
- If your account region doesn't match your network IP region, checkout or changing your region may be blocked by Epic.
- E宝 is not an official Epic app, and changes to Epic's interfaces may cause some features to stop working.

## Channel & Community

- Release channel: https://t.me/jieximy
- Community group: http://t.me/jieximy1
- Author: 桀翕

## Disclaimer

E宝 is an unofficial third-party tool and is not affiliated with Epic Games in any way. Epic, Epic Games Store, and Fortnite are trademarks of Epic Games, Inc. You bear full responsibility for any consequences arising from using this software.
