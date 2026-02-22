import discord
from discord.ext import commands
import time
import datetime

BAD_WORDS = ["küfür1", "küfür2", "küfür3"]

class Protection(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.user_messages = {}

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        # Küfür engel
        if any(word in message.content.lower() for word in BAD_WORDS):
            await message.delete()
            await message.channel.send(f"{message.author.mention} küfür yasak!")
            return

        # Spam engel
        now = time.time()
        user_id = message.author.id

        if user_id not in self.user_messages:
            self.user_messages[user_id] = []

        self.user_messages[user_id].append(now)
        recent = [t for t in self.user_messages[user_id] if now - t < 5]
        self.user_messages[user_id] = recent

        if len(recent) >= 6:
            timeout_until = discord.utils.utcnow() + datetime.timedelta(seconds=30)
            await message.author.timeout(timeout_until)
            await message.channel.send(f"{message.author.mention} spam yapma!")

        await self.bot.process_commands(message)

async def setup(bot):
    await bot.add_cog(Protection(bot))
