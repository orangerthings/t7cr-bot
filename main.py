import asyncio
import discord
from discord.ext import commands
import os

from dotenv import load_dotenv
load_dotenv()

class DiscordBot(commands.Bot):
    async def setup_hook(self):
        await self.load_extension("extensions.time")
        await self.tree.sync()

    async def on_ready(self):
        print(f"Logged in as {self.user}!")

intents = discord.Intents.default()
intents.message_content = True

bot = DiscordBot(command_prefix="/", help_command=None, intents=intents)

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

async def main():
    discord.utils.setup_logging()
    async with bot:
        await bot.start(DISCORD_BOT_TOKEN)

asyncio.run(main())