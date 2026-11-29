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
    pass
