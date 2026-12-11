# Connect your accounts

You do not need any of this to use free assisted posting. The automatic connectors below are early integrations; test with a harmless post before scheduling anything important.

## Discord (easiest automatic option)
1. Open a Discord server where you manage webhooks.
2. Open Server Settings → Integrations → Webhooks → New Webhook.
3. Choose the destination channel and copy the webhook URL.
4. In OrbitPost → Connections, choose Discord, paste that URL, and save for this session.
5. Write a harmless test message, choose Automatic and Discord, add it to the queue, then resume.
6. Check the destination channel. Treat the webhook URL like a password.
[Official instructions](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks)

## Telegram
1. Open Telegram, find the official @BotFather, and send /newbot.
2. Follow the instructions and copy the token. Do not share it.
3. Add your bot to the channel you manage as an admin with permission to post.
4. For a public channel, use its @username as the destination. For a private chat/channel, use its numeric chat ID obtained through the official bot API; a private user must initiate contact with the bot first.
5. Paste the token and destination into OrbitPost. Queue a test and resume.
[Official bot guide](https://core.telegram.org/bots) · [Bot API](https://core.telegram.org/bots/api#sendmessage)

## LinkedIn (advanced)
1. For no setup, use assisted mode and paste into the LinkedIn feed composer.
2. For automatic text posts, create your own app in the [LinkedIn developer portal](https://www.linkedin.com/developers/apps).
3. Request the Share on LinkedIn product. Follow the official OAuth instructions to obtain a **member** access token with w_member_social. Obtain your member Person URN using the authorized identity flow.
4. Paste the token and urn:li:person:… into OrbitPost. These posts are public.
5. Test a post. Tokens expire; reconnect when necessary. OrbitPost does not yet implement OAuth consent or refresh itself.
[Official Share on LinkedIn guide](https://learn.microsoft.com/en-us/linkedin/consumer/integrations/self-serve/share-on-linkedin)

## X (advanced; may cost money)
1. For free posting, use assisted mode; it opens the X composer.
2. For direct posting, create a project/app at the [X developer portal](https://developer.x.com/) and review billing.
3. Obtain an OAuth 2.0 user-context token with write access, including tweet.write and the other required scopes. App-only bearer tokens cannot publish on behalf of a user.
4. Paste the user token in OrbitPost. Confirm the selected account before sending and check billing.
[Official API documentation](https://docs.x.com/x-api/posts/create-post) · [Pricing](https://docs.x.com/x-api/getting-started/pricing)

## Safety
Never send tokens to anyone or commit them to GitHub. Credentials exist only in the local process memory, not the database. If you reconnect with a different account, review the old queue before resuming. For unexpected or uncertain delivery, inspect the platform first. Do not use OrbitPost to spam, impersonate, or circumvent API restrictions.
