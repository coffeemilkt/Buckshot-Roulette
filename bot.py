import argparse

import discord
from discord.ext import commands
from discord.ext import tasks


class Bot(commands.Bot):

    # Subclass used to override setup_hook()

    channel: discord.TextChannel

    def __init__(self):
        super().__init__(intents=discord.Intents.all(), command_prefix=[])

        # Read bot token from token.txt. TODO: use dotenv instead
        # https://pypi.org/project/python-dotenv/

        with open("token.txt") as file:
            self._token = file.read().strip()

    async def setup_hook(self):
        self.setup.start()

    @tasks.loop(count=1)
    async def setup(self):
        await self.wait_until_ready()

        # Sync command tree if -s or --sync provided

        # The bot's commands could be desynced if it was previously run
        # with different commands (e.g. different codebase). Users also
        # need to restart their Discord client to see the updated
        # commands

        # tasks.loop() ensures this code runs once only, when the bot is
        # first started up

        parser = argparse.ArgumentParser()
        parser.add_argument("-s", "--sync", action="store_true")
        args = vars(parser.parse_args())
        if args["sync"]:
            await self.tree.sync()

    def run(self):
        super().run(self._token)


bot = Bot()


@bot.tree.command(name="ping", description="Say hello to this bot.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Hello!")


@bot.tree.command(name="quit", description="Stop running this bot.")
async def quit(interaction: discord.Interaction):
    await interaction.response.send_message(":koala:")
    await bot.close()


bot.run()
