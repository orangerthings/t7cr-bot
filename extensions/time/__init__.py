import aiohttp
import discord
from discord import app_commands
from discord.ext import commands, tasks
import json
import requests

import utils.jsondata as jsondata

class ExtensionCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.session = aiohttp.ClientSession()
        self.update_time.start()

    async def get_time_from_api(self):
        endpoint = "http://localhost:1337/api/time"
        async with self.session.get(endpoint) as resp:
            resp.raise_for_status()
            return await resp.json()

    extension_commands = app_commands.Group(name="time", description="Commands related to time.", guild_only=True)
    @extension_commands.command(name="today", description="the date today in the minecraft server")
    async def today(self, interaction: discord.Interaction):
        data = await self.get_time_from_api()
        await interaction.response.send_message(f"Today's date in the Minecraft server is: {data['days']}/{data['months']}/{data['years']}")

    @extension_commands.command(name="ping", description="ping")
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message("Release me!")

    @tasks.loop(seconds=10)
    async def update_time(self):
        time_channel_id = jsondata.read_json("extensions/time/config.json").get("time_channel_id")
        if time_channel_id:
            channel = self.bot.get_channel(time_channel_id)
            data = await self.get_time_from_api()
            await channel.edit(name=f"{data['days']}-{data['months']}-{data['years']}-Ingame")
    
    @update_time.before_loop
    async def before_update_time(self):
        await self.bot.wait_until_ready()

async def setup(bot: commands.Bot):
    await bot.add_cog(ExtensionCog(bot))
    print("Time extension loaded")