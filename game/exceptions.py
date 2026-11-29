class GameError(Exception):
    """Base exception for game-related errors."""
    pass

class DeadPlayerError(GameError):
    """Raised when an eliminated player is targeted"""
    pass

class GameOverError(GameError):
    """Raised when an action is attempted after the game has concluded"""
    pass

class ItemNotOwnedError(GameError):
    """Raised when attempting to use an item you don't have"""
    pass
