import discord
from discord.ext import commands

class TicketView(discord.ui.View):
    @discord.ui.button(label="🎫 Ticket Aç", style=discord.ButtonStyle.green)
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):

        category = discord.utils.get(interaction.guild.categories, name="Tickets")

        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
            interaction.user: discord.PermissionOverwrite(read_messages=True)
        }

        channel = await interaction.guild.create_text_channel(
            name=f"ticket-{interaction.user.name}",
            overwrites=overwrites,
            category=category
        )

        embed = discord.Embed(
            title="Destek Talebi Oluşturuldu",
            description="Yetkililer en kısa sürede ilgilenecektir.",
            color=discord.Color.blue()
        )

        await channel.send(embed=embed)
        await interaction.response.send_message(f"Ticket açıldı: {channel.mention}", ephemeral=True)

class Ticket(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command(name="ticketpanel", description="Ticket paneli oluşturur")
    async def ticketpanel(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Destek Sistemi",
            description="Butona basarak destek talebi oluşturabilirsiniz.",
            color=discord.Color.green()
        )
        await interaction.response.send_message(embed=embed, view=TicketView())

async def setup(bot):
    await bot.add_cog(Ticket(bot))
