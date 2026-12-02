#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str = "unknown",
                 height: int = 0, age: int = 0) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", 25, 30)
    tulip = Plant("Tulip", 80, 45)
    orchid = Plant("Orchid", 15, 120)
    rose.show()
    tulip.show()
    orchid.show()
