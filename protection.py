import discord
from discord.ext import commands
from discord import app_commands

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ban", description="Kullanıcıyı banlar")
    async def ban(self, interaction: discord.Interaction, user: discord.Member, reason: str = "Belirtilmedi"):
        if not interaction.user.guild_permissions.ban_members:
            await interaction.response.send_message("Yetkin yok!", ephemeral=True)
            return
        await user.ban(reason=reason)
        await interaction.response.send_message(f"{user} banlandı.")

    @app_commands.command(name="kick", description="Kullanıcıyı atar")
    async def kick(self, interaction: discord.Interaction, user: discord.Member):
        if not interaction.user.guild_permissions.kick_members:
            await interaction.response.send_message("Yetkin yok!", ephemeral=True)
            return
        await user.kick()
        await interaction.response.send_message(f"{user} atıldı.")

async def setup(bot):
    await bot.add_cog(Moderation(bot))
