import enum
import random


class Shell(enum.Enum):

    LIVE = 1
    BLANK = 0


class Shotgun:

    def __init__(self):
        self.shells: list[Shell] = []
        self.double_damage = False

    def reload(self):
        self.shells.clear()  # just in case it's not already empty
        n_blanks, n_lives = random.choice(SEEDS)
        self.shells.extend([Shell.BLANK] * n_blanks + [Shell.LIVE] * n_lives)
        random.shuffle(self.shells)


SEEDS = [
    (1, 1),
    (1, 2),
    (1, 3),
    (2, 1),
    (2, 2),
    (2, 3),
    (2, 4),
    (3, 1),
    (3, 2),
    (3, 3),
    (3, 4),
    (3, 5),
    (4, 2),
    (4, 3),
    (4, 4),
    (5, 3),
]
