from game.player import Player
from game.shotgun import Shotgun


class State:

    players: list[Player]
    current_player: Player
    shotgun: Shotgun
