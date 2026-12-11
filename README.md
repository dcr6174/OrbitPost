<div align="center">
<img src="docs/brand.svg" alt="OrbitPost — Write once. Publish everywhere." width="1000">

**Your social media workspace. Your computer. Your rules.**

[![MIT License](https://img.shields.io/badge/license-MIT-7767f7)](LICENSE)
[![Tests](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml/badge.svg)](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml)

[Download Windows build](https://github.com/dcr6174/OrbitPost/actions/workflows/windows.yml) · [Source ZIP](https://github.com/dcr6174/OrbitPost/archive/refs/heads/main.zip) · [Connect platforms](#connect-your-platforms) · [Get help](https://github.com/dcr6174/OrbitPost/issues)
</div>

## Start here — choose ONE installation method

No coding required. Choose the method for your computer.

### Method 1 — Windows setup wizard (recommended)
1. At the top of this repository click **Actions**.
2. Click **Windows installer** in the left menu.
3. Choose the latest successful run (green tick).
4. Scroll to Artifacts, click **OrbitPost-Windows**, and download the ZIP. GitHub may require sign-in.
5. Find the ZIP in Downloads, right-click → Extract All → Extract.
6. Open the extracted folder and double-click **OrbitPost-Setup.exe**.
7. Follow the wizard: Next → choose desktop shortcut if desired → Install → Finish.
8. Open OrbitPost from Start menu or desktop. If a browser doesn't open, type http://127.0.0.1:8765/ in the address bar.

Python is included in this build. No Git, Node.js or coding needed. Unsigned development builds: verify the source before running.

### Method 2 — Windows portable
1. Follow steps 1–5 in Method 1.
2. Double-click **OrbitPost.exe**, not the setup file.
3. Leave the launcher open. Open http://127.0.0.1:8765/ if needed.

### Method 3 — Windows source ZIP (fallback)
1. Open python.org → Downloads → Windows; download Python 3.10+.
2. Open the installer, tick Add Python to PATH if offered, and click Install Now.
3. Return here, click Code → Download ZIP.
4. Right-click the ZIP → Extract All → Extract.
5. Double-click Start OrbitPost.bat inside the extracted folder.
6. If the browser doesn't open, visit http://127.0.0.1:8765/.

### Method 4 — macOS and Linux
1. Install Python 3.10+ if needed from the official installer or distribution package manager.
2. Click Code → Download ZIP in this repository, extract it.
3. Open Terminal in the extracted folder (on macOS type cd and a space, drag the folder into Terminal, press Enter).
4. Type **python3 server.py**, press Enter.
5. Visit http://127.0.0.1:8765/ if the browser doesn't open.

Keep the launcher open and computer awake for automatic posting. Closing the launcher stops it.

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
| Bluesky | Prefilled composer | Planned | See individual steps below |
| Threads | Copy and open | Planned | See individual steps below |
| Mastodon | Copy and choose instance | Planned | See individual steps below |
| Facebook | Copy and open | Planned | See individual steps below |
| Instagram | Copy and open | Planned | See individual steps below |
| YouTube | Copy and open Studio | Planned | See individual steps below |
| TikTok | Copy and open upload | Planned | See individual steps below |
| Reddit | Copy and open submit | Planned | See individual steps below |
| Pinterest | Copy and open | Planned | See individual steps below |

### X (Twitter)
**Free method:** Choose X in assisted mode, write a post, Add to queue, then Open platform. Review the prefilled text and click Post.

**Automatic method:**
1. Open developer.x.com in your browser and sign in.
2. Create a developer project/app if eligible. Review API billing.
3. In user authentication settings enable OAuth 2.0, user-context read/write permissions and public client type where offered.
4. Register this exact callback: **http://127.0.0.1:8765/oauth/callback**.
5. Copy the Client ID.
6. In OrbitPost Connections → Connect X or LinkedIn with OAuth, choose X and paste the Client ID.
7. Click Authorize in browser, review permissions, approve if you agree.
8. In Composer select Automatic and X, write a harmless test, add to queue, review and resume automatic publishing.
9. Verify your X profile and charges.

**Manual alternative:** In Connections select X, paste a valid user-context OAuth token with tweet.read, tweet.write and users.read permissions, then Save for this session. App-only bearer tokens cannot publish for a user.

### LinkedIn
**Free method:** Select LinkedIn in assisted mode, queue, copy text, open LinkedIn, sign in, click Start a post, paste and publish.

**Automatic method:**
1. Open linkedin.com/developers/apps and sign in.
2. Create an app, supplying the requested information and associated LinkedIn Page.
3. In Products request Share on LinkedIn and Sign In with LinkedIn using OpenID Connect. Approval may be required.
4. In Auth register **http://127.0.0.1:8765/oauth/callback** if accepted for your app.
5. Copy Client ID and Client Secret.
6. In OrbitPost Connections → OAuth, choose LinkedIn and enter both.
7. Click Authorize in browser and approve only desired permissions (openid, profile, w_member_social).
8. In Composer select Automatic and LinkedIn, write a test, add to queue, review and resume.
9. Verify your profile. These posts are public. If approval or callback fails, use assisted mode.

**Manual alternative:** Select LinkedIn in Connections, enter your authorized member access token with w_member_social and person URN (urn:li:person:YOUR_ID), then Save for this session.

### Discord (automatic)
1. Open a server where you can manage webhooks.
2. Click server name → Server Settings → Integrations → Webhooks → New Webhook.
3. Choose the destination channel and copy its webhook URL.
4. In OrbitPost Connections choose Discord, paste the URL and Save for this session.
5. In Composer choose Automatic and Discord, write a test, add to queue, review and resume.
6. Verify the destination channel. Keep the webhook URL private.

### Telegram (automatic)
1. Open Telegram, find official verified @BotFather.
2. Send /newbot, follow prompts and copy the bot token.
3. Open your channel's administrator settings, add the bot with permission to post.
4. Note the public @channel username. Private destinations require a numeric chat ID obtained via official bot API; private users must first start the bot.
5. In OrbitPost Connections choose Telegram, paste the token and destination, then Save for this session.
6. Compose a test, select Automatic and Telegram, add to queue, review and resume.
7. Verify delivery. Keep the token private.

### Bluesky
1. Choose Free assisted mode and Bluesky, write and queue your post.
2. Click Open platform, sign in and review the prefilled composer.
3. Attach media manually if needed, publish, and mark posted in OrbitPost.

### Mastodon
1. Select Free assisted and Mastodon, write and queue.
2. Copy text and open platform (instance directory).
3. Select your existing server and sign in, paste text, attach media and publish.

### Threads
1. Select Threads in Free assisted mode, write and queue.
2. Copy text and open Threads; sign in.
3. Open composer, paste, attach media and post.

### Facebook
1. Select Facebook in Free assisted mode, write and queue.
2. Copy text, open Facebook and sign in.
3. Open your own profile or Page, create a post, paste, attach and publish.

### Instagram
1. Choose Instagram in Free assisted mode and queue a caption.
2. Download any attached image from OrbitPost, copy caption and open Instagram.
3. Sign in, click Create, choose media, paste caption and share. Media is normally required.

### YouTube
1. Select YouTube in Free assisted mode and queue a title or description.
2. Copy text, open YouTube Studio, sign in.
3. Click Create → Upload videos, select your video, paste title/description.
4. Complete required settings, review visibility and publish or schedule in YouTube. OrbitPost does not upload videos.

### TikTok
1. Choose TikTok in Free assisted mode, queue caption.
2. Copy text and open upload page, sign in.
3. Choose your video, paste caption, review and post.

### Reddit
1. Choose Reddit in Free assisted mode, write and queue text.
2. Copy text, open Reddit and sign in.
3. Choose the appropriate community, enter title/body, check rules and submit.

### Pinterest
1. Choose Pinterest in Free assisted mode and queue description.
2. Download any image, copy text, open Pinterest and sign in.
3. Choose Create Pin, upload image, paste description, select board and publish.

## Schedule posts — step by step
1. Click Composer, write your message, select platforms and publishing method.
2. Choose date/time (your timezone), then Add to queue; Save draft keeps it unfinished.
3. Click Calendar & queue, choose a date to filter or Show all posts.
4. Click Reschedule to change the time; Queue now activates a draft.
5. Automatic mode: connect the API, check queue, resume scheduler and keep computer awake.
6. Pause to stop new automatic deliveries; an in-flight request cannot be cancelled.
7. After restart, reconnect credentials, review due jobs and resume.
8. Needs review means check actual social account before retrying.

## Local AI — step by step
1. Open ollama.com/download and install Ollama.
2. Open Command Prompt or Terminal, type **ollama pull llama3.2**, press Enter.
3. Keep Ollama running; disable cloud features if you want local-only generation.
4. Open Composer → Write with local AI, enter llama3.2 and a prompt.
5. Click Generate draft. Review and edit before publishing.

## Features and screenshots

Actual browser captures of the application, with temporary sample drafts and no connected social accounts.

<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/desktop-dark.png" alt="Actual dark dashboard" width="100%">

<details>
<summary>More actual screenshots: light, composer, calendar, connections and mobile</summary>

<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/desktop-light.png" alt="Actual light dashboard" width="100%">
<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/composer.png" alt="Actual composer" width="720">
<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/calendar.png" alt="Actual calendar" width="100%">
<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/connections.png" alt="Actual connections" width="100%">
<img src="https://raw.githubusercontent.com/dcr6174/OrbitPost/screenshots/mobile.png" alt="Actual mobile interface" width="390">

</details>

- Composer with preview, light and dark modes, per-platform queue and drafts.
- Monthly calendar: select a date to filter posts and set a draft's time; reschedule existing jobs.
- Images: one PNG, JPEG or WebP up to 2 MB per post; automatic image delivery for Discord and Telegram only.
- Local activity analytics: confirmed posts, needs-review counts and seven-day publishing activity. No fabricated engagement metrics.
- Optional OAuth for X and LinkedIn using your own developer app. Tokens remain session-only; reconnect after expiry/restart.
- Optional local AI: install [Ollama](https://ollama.com/download), download a local model with **ollama pull llama3.2**, keep Ollama running, then open Write with local AI and generate a draft. Review before publishing. Cloud models are not intended; use a downloaded local model with cloud features disabled.
- JSON export contains post records and image metadata, not image bytes; download images separately. No restore/import yet.

Actual screenshots are produced by the [test workflow](https://github.com/dcr6174/OrbitPost/actions/workflows/check.yml). Select a successful run and download **orbitpost-screenshots** for desktop dark/light and mobile. The workflow publishes actual captures to the screenshots branch. If not available yet, check Actions → Test and capture workspace.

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

MIT licensed. Original implementation, inspired by public workflows in Postiz, Buffer, Mixpost, OpenPublish, Typefully and Socioboard.
