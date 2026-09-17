#!/usr/bin/env python3

class Plant:
    def __init__(
        self, name: str = "unknown", height: float = 0.0, age: int = 0
    ) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self.growth = 1.0

        self.set_age(age)
        self.set_height(height)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def set_height(self, newHeight: float) -> None:
        if newHeight >= 0:
            self._height = newHeight
        else:
            print(f"{self.name}: Error, height can't be negative.")
            print("Height update rejected")

    def set_age(self, newAge: int) -> None:
        if newAge >= 0:
            self._age_days = newAge
        else:
            print(f"{self.name}: Error, age can't be negative.")
            print("Age update rejected")

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 2)}cm, "
              f"{self._age_days} days old")

    def age(self) -> None:
        self._age_days += 1

    def grow(self) -> None:
        self._height += 0.8
        self.growth += 0.8


class Flower(Plant):
    def __init__(self, name: str = "unknown", height: float = 0.0,
                 age: int = 0, color: str = "unknown") -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_bloom = False

    def bloom(self) -> None:
        if self.is_bloom:
            print(f"{self.name} is blooming beautifully!")
            self.is_bloom = False
        else:
            print(f"{self.name} has not bloomed yet")
            self.is_bloom = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")


class Tree(Plant):
    def __init__(self, name: str = "unknown", height: float = 0.0,
                 age: int = 0, trunk_diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm "
            f"long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str = "unknown", height: float = 0,
                 age: int = 0, harvest_season: str = "unknown") -> None:
        super().__init__(name, height, age)
        self.nutritional_value = 0
        self.harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest_season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        self.nutritional_value += 3
        super().grow()

    def age(self) -> None:
        self.nutritional_value += 2
        super().age()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 18.0, 10, "Red")
    rose.show()
    rose.bloom()
    print("[asking the rose to bloom]")
    rose.set_age(17)
    rose.show()
    rose.bloom()
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("")
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(1, 21):
        tomato.grow()
        tomato.age()
    tomato.show()
