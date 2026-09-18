#!/usr/bin/env python3

import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print("Initial list of players:", players)
    players_cap = [player.capitalize() for player in players]
    print("New list with all names capitalized:", players_cap)
    players_only_cap = [player for player in players
                        if player == player.capitalize()]
    print("New list of capitalized names only:", players_only_cap)
    print()
    players_dict = {player: random.randint(1, 1000) for player in players_cap}
    print("Score dict:", players_dict)
    avg = sum(players_dict.values()) / len(players_dict)
    print("Score average is", round(avg, 2))
    players_avg_dict = {player: value for player, value in players_dict.items()
                        if value > avg}
    print("High scores:", players_avg_dict)
