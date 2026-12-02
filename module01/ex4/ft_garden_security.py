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


if __name__ == "__main__":
    rose = Plant("Rose", 12, 29)
    print("=== Garden Security System ===")
    print("Plant Created: ", end="")
    rose.show()
    print("")
    rose.set_age(30)
    rose.set_height(25.4)
    print(f"Age updated: {rose.get_age()} days")
    print(f"Height updated: {rose.get_height()}cm\n")
    rose.set_height(-1)
    rose.set_age(-1)
    print("\nCurrent state: ", end="")
    rose.show()
