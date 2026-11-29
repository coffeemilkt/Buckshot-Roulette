from typing import Callable

from game.item import Item
from game.state import State

item_abilities: dict[Item, Callable[[State], None]] = {}


def item(item: Item):
    def decorator(func):
        item_abilities[item] = func
        return func

    return decorator


@item(Item.HAND_SAW)
def use_hand_saw(state: State):
    state.shotgun.double_damage = True


@item(Item.MAGNIFYING_GLASS)
def use_magnifying_glass(state: State):
    print(state.shotgun.shells[-1])
    # TODO: output this properly


@item(Item.BEER)
def use_beer(state: State):
    shell = state.shotgun.shells.pop()
    print(shell)
    # TODO: output which shell was ejected

    if not state.shotgun.shells:
        state.reset_round()


@item(Item.CIGARETTE_PACK)
def use_cigarette_pack(state: State):
    # TODO: consider adding a property in State
    state.turn_order.current_player.charges += 1


@item(Item.HANDCUFFS)
def use_handcuffs(state: State):
    """Skip the turn of the next player."""
    # TODO: consider adding a property in State
    state.turn_order.next_player.turn_skipped = True
