from game.player import Player


class TurnManager:
    """Keep track of whose turn it is."""

    def __init__(self, players: list[Player]):
        self.players = players
        self.current_index = 0

    @property
    def current_player(self):
        return self.players[self.current_index]

    @property
    def next_player(self):
        """Return the next alive player."""
        # TODO: refactor duplicate code with function below
        next_index = (self.current_index + 1) % len(self.players)
        while not self.players[next_index].charges:
            next_index = (self.current_index + 1) % len(self.players)
        return self.players[next_index]

    def go_next(self):
        """Pass the turn to the next alive player."""
        next_index = (self.current_index + 1) % len(self.players)
        while not self.players[next_index].charges:
            next_index = (self.current_index + 1) % len(self.players)
        self.current_index = next_index
