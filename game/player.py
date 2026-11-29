from game.item import Item


class Player:

    def __init__(self, name: str):
        self.name = name
        self.charges = 3
        self.inventory: list[Item] = []

        self.turn_skipped = False
