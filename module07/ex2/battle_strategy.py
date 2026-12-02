from abc import ABC, abstractmethod
from ex0.cards import Creature
from ex1.capabilities import (Bloomelle, HealCapability, Morphagon, Shiftling,
                              Sproutling, TransformCapability)


class InvalidStrategyError(Exception):
    def __init__(self, msg: str) -> None:
        super().__init__(msg)


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature "
                f"'{creature.name}' for this normal strategy"
            )

        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature "
                f"'{creature.name}' for this agressive strategy"
            )
        if isinstance(creature, (Shiftling, Morphagon)):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                "Battle error, aborting tournament: Invalid Creature "
                f"'{creature.name}' for this defensive strategy"
            )
        if isinstance(creature, (Sproutling, Bloomelle)):
            print(creature.attack())
            print(creature.heal())
