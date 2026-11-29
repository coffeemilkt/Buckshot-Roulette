import discord
from discord.ext import commands

bot = commands.Bot(intents=discord.Intents.all(), command_prefix=[])


@bot.event
async def on_ready():
    pass


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return
    # message.channel.send("hello!")


@bot.tree.command(name="ping", description="Say hi to the bot.")
async def ping(interaction: discord.Interaction, message: str):
    await interaction.channel.send("hello! " + message)


@bot.tree.command(name="quit", description="Quit the bot.")
async def close(interaction: discord.Interaction):
    await interaction.channel.send("Bye")
    await bot.close()


if __name__ == "__main__":
    with open("token.txt") as file:
        token = file.read()
    bot.run(token)
