<div align="center">
  <img src="web/logo.svg" width="80" alt="OrbitPost logo">
  <h1>OrbitPost</h1>
  <h3>Write once. Publish everywhere.</h3>
  <p>Free, open-source, local-first social publishing and scheduling.</p>
  <p><a href="https://github.com/dcr6174/OrbitPost/archive/refs/heads/main.zip">Download ZIP</a> · <a href="#quick-start-no-coding-required">Quick start</a> · <a href="docs/CONNECT.md">Connect platforms</a> · <a href="https://github.com/dcr6174/OrbitPost/issues">Get help</a></p>
</div>

![Illustrated OrbitPost dashboard concept](docs/dashboard.svg)

*Design illustration, not a captured screenshot. The actual app is available in this repository; see the screenshot workflow for runtime captures.*

## Screenshots

The screenshot workflow captures the real desktop dark, desktop light and mobile layouts after a browser smoke test. Open the [Actions tab](https://github.com/dcr6174/OrbitPost/actions), choose a successful **Test and capture workspace** run, and download the **orbitpost-screenshots** artifact. If no successful run exists yet, the screenshots are not available.

## What is OrbitPost?

A lightweight workspace for writing posts, scheduling them, and sharing them across social media from your own computer. No OrbitPost account, cloud database, Docker, subscription, or package installation required. Platform account and API rules still apply.

**Early starter version:** text posts only. Direct connectors are implemented against official endpoints but have not yet been verified with real accounts. Assisted mode is the easiest and free option.

## Quick start (no coding required)

### Windows — recommended
1. Install [Python 3.10 or newer](https://www.python.org/downloads/). On the installer, tick **Add Python to PATH** if offered.
2. Click [Download OrbitPost ZIP](https://github.com/dcr6174/OrbitPost/archive/refs/heads/main.zip).
3. Right-click the ZIP file → **Extract All** → open the extracted OrbitPost folder.
4. Double-click **Start OrbitPost.bat**. A small command window opens, then your browser opens OrbitPost.
5. If your browser does not open automatically, visit **http://127.0.0.1:8765/**.

Keep the command window open while you use OrbitPost. Closing it stops publishing. You don't need to install Git, Node.js, Docker or an editor.

### macOS and Linux
Install Python 3.10+ if necessary, download and extract the ZIP, then open Terminal in the extracted folder and run:

    python3 server.py

### Your first post (no API keys)
1. Type your message in **Create a post**.
2. Select X, LinkedIn, Bluesky or another assisted platform.
3. Leave **Free · Open platform and publish yourself** selected.
4. Click **Add to queue**.
5. In the queue, click **Copy text** and **Open platform**. Paste the text if needed, review it and publish on the official site.
6. Click **Mark posted** after verifying your post. OrbitPost never claims a manual post was published automatically.

## Platform support

| Platform | Free assisted posting | Direct API |
|---|---|---|
| X | Open prefilled composer | Implemented, user token and paid API may be required |
| LinkedIn | Copy and open feed | Implemented, developer app and user token required |
| Bluesky | Open prefilled composer | Planned |
| Discord | — | Implemented, official webhook |
| Telegram | — | Implemented, official bot API |
| Threads, Mastodon, Facebook, Instagram, YouTube, TikTok, Reddit, Pinterest | Copy and open official site | Planned |

Assisted mode requires your own final click and does not run when you are away. Some networks may require additional steps or media in their own interface. The Mastodon shortcut opens the server directory so you can choose your instance. Direct API fees, rate limits and eligibility are controlled by each platform. OrbitPost does not bypass them.

## Automatic posting
Read the [connection guide](docs/CONNECT.md). Connect a platform, choose **Automatic**, write your post and select a time. Review the queue, then explicitly resume automatic publishing. The app starts paused every time. Keep the computer awake and the launcher running. Credentials stay in memory and must be re-entered after restarting. Missed jobs remain in the queue; review them before resuming.

A failed or uncertain delivery is marked **Needs review**, not automatically retried, so you can check for duplicates. Pausing prevents new sends but cannot cancel an already-started network request.

## What's included
- Responsive dark/light workspace, live preview, platform selection and character checks.
- Local drafts, independent per-platform queue entries, scheduled publishing, and manual confirmation.
- Official text publishing adapters for X, LinkedIn, Telegram and Discord.
- Local JSON export, pause control, session-only credentials, no telemetry.
- MIT license, no required third-party Python packages.

## Data and privacy
Workspace records are stored in the .orbitpost folder in your home directory. They are not encrypted; keep your device secure. Tokens are never written to workspace files. Publishing sends the post and necessary credentials to the platform you choose. The app binds only to 127.0.0.1 and is for one trusted local user; do not expose it to the internet. Export your posts before deleting local records. JSON import is not yet implemented.

## Troubleshooting
| Problem | What to do |
|---|---|
| Python not found | Install Python and reopen the launcher. |
| Browser did not open | Visit http://127.0.0.1:8765/ manually. |
| Port already in use | Close any existing OrbitPost window and try again. |
| Scheduled post did not send | Check that the computer is awake, scheduler resumed and credentials configured. |
| Needs review | Check the platform first, then remove/recreate the job only if it was not posted. |
| X asks for payment | Use free assisted mode or configure your own paid API access. |

## Roadmap
Media attachments, full OAuth login and refresh, more direct platforms, multi-account profiles, calendar month view, local AI, installer binaries, analytics, accessibility and security review. These are planned, not advertised as working today.

## Developers
Run the standard library test suite:

    python -m unittest discover -s tests -v

See [SECURITY.md](SECURITY.md) for reporting issues. Inspired by public product workflows from [Postiz](https://github.com/gitroomhq/postiz-app) and [OpenPublish](https://github.com/azeemkafridi/openpublish). This starter uses original code, not copied AGPL implementation.

Licensed under [MIT](LICENSE).
