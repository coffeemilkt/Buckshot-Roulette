from game.item import Item
from game.items import item_abilities
from game.player import Player
from game.shotgun import Shell
from game.state import State


class Game:

    def __init__(self, players: list[Player]):
        self.state = State(players)

    @property
    def players(self):
        return self.state.players

    @property
    def current_player(self):
        return self.state.turn_order.current_player

    @property
    def shotgun(self):
        return self.state.shotgun

    @property
    def turn_order(self):
        return self.state.turn_order

    @property
    def over(self):
        return not self.players[0].charges and not self.players[1].charges

    def shoot_player(self, player: Player):
        if self.over:
            # TODO: use a custom exception type, not Exception
            raise Exception("game over")
        if not player.charges:
            # TODO: use a custom exception type, not Exception
            raise Exception("cannot shoot dead player")

        # Do the actual shooting part
        shell = self.shotgun.shells.pop()
        if shell == Shell.LIVE:
            player.charges -= 1

        # Stop if game over
        if self.over:
            return

        # Reload shotgun if empty
        if not self.shotgun.shells:
            self.state.reset_round()

        # Pass turn to next player if applicable
        if shell == Shell.LIVE or player != self.current_player:
            self.shotgun.double_damage = False
            self.turn_order.go_next()

    def use_item(self, item: Item):
        if self.over:
            # TODO: use a custom exception type, not Exception
            raise Exception("game over")
        if item not in self.current_player.inventory:
            # TODO: use a custom exception type, not Exception
            raise Exception("you do not have this item")

        # Find corresponding function and call it
        if item not in item_abilities:
            raise NotImplementedError("item not implemented")
        item_abilities[item](self.state)
