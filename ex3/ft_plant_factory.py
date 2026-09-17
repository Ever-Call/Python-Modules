#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str = "unknown", height: float = 0.0,
                 age: int = 0) -> None:
        self.name = name
        self.height = height
        self.age_days = age
        self.growth = 0.0

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, "
              f"{self.age_days} days old")

    def age(self) -> None:
        self.age_days += 1

    def grow(self) -> None:
        self.height += 0.8
        self.growth += 0.8


if __name__ == "__main__":
    tulip = Plant("Tulip", 15, 18)
    rose = Plant("Rose", 7, 1)
    orchid = Plant("Orchid", 13.6, 20)
    lily = Plant("Lily", 20, 40)
    daisy = Plant("Daisy", 1, 1)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    tulip.show()
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    orchid.show()
    print("Created: ", end="")
    lily.show()
    print("Created: ", end="")
    daisy.show()
