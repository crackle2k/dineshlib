import os
import sys

import discord
from discord import app_commands
from dotenv import load_dotenv


def require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing {name}. Please set the {name} environment variable.")
    return value


class SwoopyClient(discord.Client):
    def __init__(self, guild_id: str | None = None) -> None:
        super().__init__(
            intents=discord.Intents.default(),
            activity=discord.Game(name="Swoop an Animal!"),
        )
        self.tree = app_commands.CommandTree(self)
        self.guild = discord.Object(id=int(guild_id)) if guild_id else None

    async def setup_hook(self) -> None:
        if self.guild is not None:
            self.tree.copy_global_to(guild=self.guild)
            await self.tree.sync(guild=self.guild)
            print(f"Registered /ping in server {self.guild.id}.")
        else:
            await self.tree.sync()
            print("Registered global slash commands.")


load_dotenv()
guild_id = os.getenv("DISCORD_GUILD_ID", "").strip() or None
client = SwoopyClient(guild_id=guild_id)


@client.event
async def on_ready() -> None:
    if client.user is not None:
        print(f"Logged in as {client.user} (ID: {client.user.id})")


@client.tree.command(name="ping", description="Replies with Pong!")
async def ping(interaction: discord.Interaction) -> None:
    try:
        await interaction.response.send_message("Pong!")
    except Exception as exc:
        print(f"Failed to respond to /ping: {exc}", file=sys.stderr)
        if not interaction.response.is_done():
            await interaction.response.send_message(
                "Something went wrong. Try again.",
                ephemeral=True,
            )


def main() -> None:
    token = require_env("DISCORD_TOKEN")
    client.run(token)


if __name__ == "__main__":
    main()
