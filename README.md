<div align="center">
<img src="docs/brand.svg" alt="OrbitPost — Write once. Publish everywhere." width="1000">

**Your social media workspace. Your computer. Your rules.**

[![MIT License](https://img.shields.io/badge/license-MIT-7767f7)](LICENSE)
[![Tests](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml/badge.svg)](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml)

[Download Windows build](https://github.com/dcr6174/OrbitPost/actions/workflows/windows.yml) · [Source ZIP](https://github.com/dcr6174/OrbitPost/archive/refs/heads/main.zip) · [Connect platforms](#connect-your-platforms) · [Get help](https://github.com/dcr6174/OrbitPost/issues)
</div>

## Start here — no coding required

**Windows:** Open the [Windows installer workflow](https://github.com/dcr6174/OrbitPost/actions/workflows/windows.yml), select a successful run, scroll to Artifacts, download OrbitPost-Windows and extract it. Double-click OrbitPost-Setup.exe (installation wizard) or OrbitPost.exe (portable). Python is bundled in a successful build. These are unsigned development builds; verify the source before running. If there is no successful run, use the fallback below.

**Source fallback:** Install [Python 3.10+](https://www.python.org/downloads/) (tick Add Python to PATH on Windows), [download the ZIP](https://github.com/dcr6174/OrbitPost/archive/refs/heads/main.zip), extract it, then double-click **Start OrbitPost.bat**. On macOS/Linux open a terminal in the extracted folder and run **python3 server.py**. The browser opens automatically; otherwise go to http://127.0.0.1:8765/.

Keep the launcher open and the computer awake. Closing it stops the scheduler. No OrbitPost account, mandatory cloud or subscription.

## Create your first post

1. Write a message, optionally attach an image, and choose your social platforms.
2. Leave **Free · Open platform and publish yourself** selected.
3. Choose a time or leave it blank. Click **Add to queue**.
4. Open the platform from the queue, paste text if needed, attach the downloaded image manually if applicable, review and publish.
5. Click **Mark posted** only after confirming the post on the platform.

Automatic mode is optional. Connect a supported official API first, review the queue, then resume the scheduler. API fees or limits are determined by the platform. Never share credentials in a GitHub issue.

## Connect your platforms

All connection instructions are right here; no separate manual required. Assisted mode requires no developer credentials but requires your own final publish action.

| Platform | Free assisted | Direct automatic | Setup |
|---|---|---|---|
| X | Prefilled composer | Text, API billing may apply | [X instructions](#x-twitter) |
| LinkedIn | Copy and open feed | Text, member authorization | [LinkedIn instructions](#linkedin) |
| Discord | — | Text and image | [Discord instructions](#discord) |
| Telegram | — | Text and image | [Telegram instructions](#telegram) |
| Bluesky | Prefilled composer | Planned | [Assisted instructions](#other-platforms) |
| Threads | Copy and open | Planned | [Assisted instructions](#other-platforms) |
| Mastodon | Copy and choose instance | Planned | [Assisted instructions](#other-platforms) |
| Facebook | Copy and open | Planned | [Assisted instructions](#other-platforms) |
| Instagram | Copy and open | Planned | [Assisted instructions](#other-platforms) |
| YouTube | Copy and open Studio | Planned | [Assisted instructions](#other-platforms) |
| TikTok | Copy and open upload | Planned | [Assisted instructions](#other-platforms) |
| Reddit | Copy and open submit | Planned | [Assisted instructions](#other-platforms) |
| Pinterest | Copy and open | Planned | [Assisted instructions](#other-platforms) |

### X (Twitter)

**Free:** Choose X in assisted mode, queue your post, then click Open platform. Review and publish on X.

**Automatic:** Visit the [X developer portal](https://developer.x.com/). Create your own app, configure OAuth 2.0 as a public client, enable user-context write permissions and register the exact callback **http://127.0.0.1:8765/oauth/callback**. In OrbitPost Connections → Connect X or LinkedIn with OAuth, select X, paste your client ID and authorize. Alternatively paste a valid user access token in manual connection settings. App-only tokens cannot post on behalf of users. [API documentation](https://docs.x.com/x-api/posts/create-post) · [Pricing](https://docs.x.com/x-api/getting-started/pricing).

### LinkedIn

**Free:** Choose LinkedIn in assisted mode, copy your text, open the feed and publish.

**Automatic:** Create an app at [LinkedIn Developers](https://www.linkedin.com/developers/apps). Request Share on LinkedIn and Sign In with LinkedIn using OpenID Connect. Register **http://127.0.0.1:8765/oauth/callback** exactly if your app accepts it. In Connections → OAuth choose LinkedIn, enter your own client ID and secret, then authorize. The app requests openid, profile and w_member_social. If callback or product access is unavailable, use assisted mode or enter a valid member token and person URN manually. Direct member posts are public. [Official setup](https://learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/share-on-linkedin).

### Discord

Open a server you manage → Server Settings → Integrations → Webhooks → New Webhook. Choose a channel and copy the webhook URL. In OrbitPost Connections choose Discord, paste the URL and save. Select Automatic and Discord, queue a harmless test, resume and check the channel. Treat the URL like a password. [Official guide](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks).

### Telegram

Open Telegram and find the official @BotFather → send /newbot → follow the instructions and copy the token. Add the bot to your channel as an administrator with posting permission. In Connections choose Telegram, paste its token and public @channel username or numeric chat ID. For private chats, the recipient must first start the bot. Queue a test message and resume. [Bot documentation](https://core.telegram.org/bots/api#sendmessage).

### Other platforms

Use assisted mode and the queue's Copy text and Open platform buttons. Bluesky opens a prefilled composer. Threads, Facebook, Instagram, YouTube Studio, TikTok, Reddit and Pinterest open their official website or composer; paste and attach manually. Mastodon opens the instance directory, so choose the instance where you have an account. Some platforms require additional media, captions or account permissions. Automatic connectors for these platforms are not yet implemented.

## Features and screenshots

![OrbitPost dashboard concept — illustration, not live screenshot](docs/dashboard.svg)

- Composer with preview, light and dark modes, per-platform queue and drafts.
- Monthly calendar: select a date to filter posts and set a draft's time; reschedule existing jobs.
- Images: one PNG, JPEG or WebP up to 2 MB per post; automatic image delivery for Discord and Telegram only.
- Local activity analytics: confirmed posts, needs-review counts and seven-day publishing activity. No fabricated engagement metrics.
- Optional OAuth for X and LinkedIn using your own developer app. Tokens remain session-only; reconnect after expiry/restart.
- Optional local AI: install [Ollama](https://ollama.com/download), download a local model with **ollama pull llama3.2**, keep Ollama running, then open Write with local AI and generate a draft. Review before publishing. Cloud models are not intended; use a downloaded local model with cloud features disabled.
- JSON export contains post records and image metadata, not image bytes; download images separately. No restore/import yet.

Actual screenshots are produced by the [test workflow](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml). Select a successful run and download **orbitpost-screenshots** for desktop dark/light and mobile. An illustration is shown until real captures are available.

## Privacy and safety

OrbitPost binds only to 127.0.0.1. Never expose it to the internet. Posts and attached image data are saved unencrypted in your home directory under .orbitpost. API credentials and OAuth secrets are held only in memory. The scheduler starts paused on restart. Resume only after checking the due queue and correct account. An uncertain delivery is marked Needs review rather than automatically retried. A pause cannot cancel a request already in flight. Use official platform APIs and do not send spam.

## Troubleshooting

| Problem | Fix |
|---|---|
| Windows build not available | Use the source ZIP and Python launcher. |
| Browser didn't open | Visit http://127.0.0.1:8765/ |
| OAuth failed | Check exact callback, app approval, permissions and client details. Assisted mode always remains available. |
| Local AI unavailable | Start Ollama and install the selected local model. |
| Automatic post didn't send | Check scheduler, credentials, time, platform billing and permissions. |
| Needs review | Check the actual platform before removing or recreating the job. |

## Development status

Early development version, not a production-certified release. The official adapters and OAuth flows require real-account verification. CI builds the Windows portable executable and setup wizard, but a successful run is required before distributing them. Video, multiple attachments, platform engagement analytics, automatic token refresh, more connectors, and security/accessibility audit remain future work.

Run tests: **python -m unittest discover -s tests -v**. Report issues via [GitHub](https://github.com/dcr6174/OrbitPost/issues). See [security guidance](SECURITY.md).

MIT licensed. Original implementation, inspired by public workflows in Postiz and OpenPublish.
