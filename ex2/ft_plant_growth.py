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
    print("=== Garden Plant Growth ===")
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        tulip.show()
        if i == 7:
            break
        tulip.grow()
        tulip.age()
    print(f"Growth this week: {tulip.growth}")
