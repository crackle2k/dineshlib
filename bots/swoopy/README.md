# swoopy

A simple Python Discord bot using `discord.py` that replies to `/ping` with `Pong!`.

## Setup

Requires Python **3.10 or newer**.

1. Create an application in the [Discord Developer Portal](https://discord.com/developers/applications).
2. Open its **Bot** page and generate a bot token.
3. In **OAuth2 → URL Generator**, select the `bot` and `applications.commands` scopes and invite the bot to your server.
4. Create a virtual environment and install dependencies:

   ```sh
   cd bots/swoopy
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```

5. Fill in `.env`:

   ```dotenv
   DISCORD_TOKEN=your_bot_token
   DISCORD_GUILD_ID=your_test_server_id
   ```

   `DISCORD_GUILD_ID` is optional; setting it registers `/ping` in that server immediately on startup instead of waiting for global command propagation.

6. Start the bot:

   ```sh
   python bot.py
   ```
