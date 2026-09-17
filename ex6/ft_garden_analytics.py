#!/usr/bin/env python3

class Plant:
    def __init__(
        self, name: str = "unknown", height: float = 0.0, age: int = 0
    ) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self.growth = 0.0

        self.set_age(age)
        self.set_height(height)

        self._stats = self.Stats()

    @staticmethod
    def verifiy_age(age: int) -> bool:
        return True if age > 365 else False

    @classmethod
    def anonymous(cls):
        return cls("Anonymous", 0.0, 0)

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
        self._stats.record_show()

    def age(self) -> None:
        self._age_days += 1
        self._stats.record_age()

    def grow(self) -> None:
        self._height += 0.8
        self.growth += 0.8
        self._stats.record_grow()

    def display_statistics(self) -> None:
        self._stats.display()

    class Stats():
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1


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
        self._produce_shade_calls = 0

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm "
            f"long and {self.trunk_diameter}cm wide."
        )
        self._produce_shade_calls += 1

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def display_statistics(self) -> None:
        super().display_statistics()
        print(f"{self._produce_shade_calls} shade")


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


class Seed(Flower):
    def __init__(self, name: str = "unknown", height: float = 0.0,
                 age: int = 0, color: str = "unknown", seeds: int = 0) -> None:
        super().__init__(name, height, age, color)
        self.seeds = seeds

    def show(self) -> None:
        super().show()

    def bloom(self) -> None:
        super().bloom()
        print(f"Seeds: {self.seeds}")
        self.seeds = 42


def display_statistics_any(cls: Plant) -> None:
    cls.display_statistics()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.verifiy_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.verifiy_age(400)}")
    print("")

    print("=== Flower")
    rose = Flower("Rose", 18.0, 10, "Red")
    rose.show()
    rose.bloom()
    print("[statistics for Rose]")
    rose.display_statistics()
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.show()
    rose.bloom()
    print("[statistics for Rose]")
    display_statistics_any(rose)
    print("")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    oak.display_statistics()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_statistics_any(oak)
    print("")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    sunflower.bloom()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.show()
    sunflower.bloom()
    print("[statistics for Sunflower]")
    display_statistics_any(sunflower)
    print("")

    print("=== Anonymous")
    anonymous = Plant.anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_statistics_any(anonymous)
