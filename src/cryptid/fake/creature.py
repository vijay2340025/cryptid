from typing import List, Union

from cryptid.model.creature import Creature

_creatures: List[Creature] = [
    Creature(
        name="Yeti",
        description="Yeti creature",
        country="FR",
        area="Brussels",
        aka="Yeti",
    ),
]


def get_all() -> List[Creature]:
    return _creatures


def get_one(name: str) -> Union[Creature, None]:
    for creature in _creatures:
        if creature.name == name:
            return creature
    return None


def create(creature: Creature) -> Creature:
    return creature


def delete(creature: Creature) -> Creature:
    return creature


def modify(creature: Creature) -> Creature:
    return creature


def replace(creature: Creature) -> Creature:
    return creature
