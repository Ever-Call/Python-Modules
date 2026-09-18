#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw_input = input("Enter new coordinates as "
                          "floats in format 'x,y,z': ").split(",")
        if (len(raw_input) != 3):
            print("Invalid syntax")
            continue
        coordinates = []
        for arg in raw_input:
            try:
                coordinates.append(float(arg))
            except ValueError as e:
                print(f"Error on parameter '{arg}': {e}")
                break
        if (len(coordinates) == 3):
            return (coordinates[0], coordinates[1], coordinates[2])


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    cord_1 = get_player_pos()
    print(f"Got a first tuple: {cord_1}")
    print(f"It includes: X={cord_1[0]}, Y={cord_1[1]}, Z={cord_1[2]}")
    distance = math.sqrt((cord_1[0])**2 + (cord_1[1])**2 + (cord_1[2])**2)
    print(f"Distance to center: {round(distance, 4)}")
    print()
    print("Get a second set of coordinates")
    cord_2 = get_player_pos()
    distance = math.sqrt((cord_1[0] - cord_2[0])**2 +
                         (cord_1[1] - cord_2[1])**2 +
                         (cord_1[2] - cord_2[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(distance, 4)}")
