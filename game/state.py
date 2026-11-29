import random

from game.item import Item
from game.player import Player
from game.shotgun import Shotgun
from game.turns import TurnManager


class State:

    def __init__(self):
        self.players = [Player("P1"), Player("P2")]
        # TODO: use real discord usernames instead of hard-coding this
        self.turn_order = TurnManager(self.players)
        self.shotgun = Shotgun()

        self.reset_round()

    def reset_round(self):
        """Reload the shotgun and distribute new items."""
        self.shotgun.reload()
        n_items = random.randint(2, 5)
        for player in self.players:
            if not player.charges:
                continue
            for _ in range(n_items):
                if len(player.inventory) >= 8:
                    continue
                player.inventory.append(random.choice(list(Item)))
