import pytest

from game.game import Game


@pytest.fixture
def game():
    return Game()


def test_shooting_deals_damage(game: Game):
    assert game.players[0] == game.current_player
    assert game.players[1].charges == 3
    game.shoot_player(game.players[1])
    assert game.players[1].charges == 2
