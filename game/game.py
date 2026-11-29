from game.item import Item
from game.player import Player
from game.items import item_abilities
from game.state import State


class Game:

    state: State

    @property
    def ongoing(self):
        pass

    def shoot_player(self, player: Player):
        pass

    def use_item(self, item: Item):
        item_abilities[item](self.state)
