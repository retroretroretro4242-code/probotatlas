import discord
from discord.ext import commands
import datetime

class AntiRaid(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        if member.created_at > datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=2):
            await member.ban(reason="AntiRaid - Yeni hesap")

async def setup(bot):
    await bot.add_cog(AntiRaid(bot))
