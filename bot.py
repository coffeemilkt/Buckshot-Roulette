import argparse

import discord
from discord.ext import commands
from discord.ext import tasks

from game.game import Game
from game.player import Player


class Bot(commands.Bot):

    # Subclass used to override setup_hook()

    channel: discord.TextChannel

    def __init__(self):
        super().__init__(intents=discord.Intents.all(), command_prefix=[])

        # Read bot token from token.txt. TODO: use dotenv instead
        # https://pypi.org/project/python-dotenv/

        with open("token.txt") as file:
            self._token = file.read().strip()

        self.game: Game | None = None
        self.players: dict[discord.User, Player] = {}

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


@bot.tree.command(
    name="join",
    description="Add yourself to the game.",
)
async def join(interaction: discord.Interaction):
    if bot.game is not None:
        await interaction.response.send_message("Cannot join after the game has started.")
        return
    if interaction.user in bot.players:
        await interaction.response.send_message("You already joined the game.")
        return
    bot.players[interaction.user] = Player(interaction.user.display_name)
    await interaction.response.send_message(
        f"**{bot.players[interaction.user].name}** joined the game."
    )


@bot.tree.command(
    name="leave",
    description="Remove yourself from the game.",
)
async def leave(interaction: discord.Interaction):
    if bot.game is not None:
        await interaction.response.send_message(
            "Cannot leave after the game has started."
        )
        return
    if interaction.user not in bot.players:
        await interaction.response.send_message("You are not in the game.")
        return
    name = bot.players[interaction.user].name
    del bot.players[interaction.user]
    await interaction.response.send_message(f"**{name}** left the game.")


@bot.tree.command(
    name="start",
    description="Start the game.",
)
async def start(interaction: discord.Interaction):
    if bot.game is not None:
        await interaction.response.send_message(
            "Cannot start game while another is in progress."
        )
        return
    if len(bot.players) < 2:
        await interaction.response.send_message(
            "Not enough players to start (need at least 2)."
        )
        return
    bot.game = Game(list(bot.players.values()))
    await interaction.response.send_message(
        "Started a new game of **Buckshot Roulette**."
    )


@bot.tree.command(
    name="stop",
    description="Stop the game.",
)
async def stop(interaction: discord.Interaction):
    if bot.game is None:
        await interaction.response.send_message("No game is in progress.")
        return
    bot.game = None
    bot.players.clear()
    await interaction.response.send_message("Game stopped.")


@bot.tree.command(
    name="help",
    description="Get help on a particular item.",
)
async def help(interaction: discord.Interaction, item: str):
    await interaction.response.send_message(
        f"You used the **help** command (this is still a WIP, sorry)."
    )
    # TODO: Implement this slash command


@bot.tree.command(
    name="info",
    description="Get information about the current game state.",
)
async def info(interaction: discord.Interaction):
    if bot.game is None:
        await interaction.response.send_message("No game is in progress.")
        return
    await interaction.response.send_message(
        "You used the **info** command (this is still a WIP, sorry)."
    )
    # TODO: Implement this slash command


@bot.tree.command(
    name="shoot",
    description="Shoot a player.",
)
async def shoot(interaction: discord.Interaction, player: discord.User):
    if bot.game is None:
        await interaction.response.send_message("No game is in progress.")
        return
    if bot.players[interaction.user] != bot.game.current_player:
        await interaction.response.send_message("It is not your turn.")
        return
    try:
        await interaction.response.send_message(
            f"You shot **{bot.players[player].name}** (this is still a WIP, sorry)."
        )
        # TODO: Implement this slash command
    except Exception as e:
        await interaction.response.send_message(f"error: {e}")


@bot.tree.command(
    name="use",
    description="Use an item.",
)
async def use(interaction: discord.Interaction, item: str):
    if bot.game is None:
        await interaction.response.send_message("No game is in progress.")
        return
    if bot.players[interaction.user] != bot.game.current_player:
        await interaction.response.send_message("It is not your turn.")
        return
    try:
        await interaction.response.send_message(
            f"You used **{item}** (this is still a WIP, sorry)."
        )
        # TODO: Implement this slash command
    except Exception as e:
        await interaction.response.send_message(f"error: {e}")


@bot.tree.command(
    name="quit",
    description="Stop running this bot.",
)
async def quit(interaction: discord.Interaction):
    await interaction.response.send_message(":koala:")
    await bot.close()


bot.run()
