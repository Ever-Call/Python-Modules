from abc import ABC, abstractmethod
from contextlib import redirect_stdout


class Creature(ABC):
    def __init__(self, name: str, type_creature: str) -> None:
        self.name = name
        self.type_creature = type_creature

    @abstractmethod
    def attack(self):
        pass

    def describe(self):
        print(f"{self.name} is a {self.type_creature} type Creature")


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self):
        return "Flameling uses Ember"


