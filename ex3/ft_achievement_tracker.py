#!/usr/bin/env python3

import random

base = ("Crafting Genius", "Strategist", "World Savior", "Speed Runner",
        "Survivor", "Master Explorer", "Treasure Hunter", "Unstoppable",
        "First Steps", "Collector Supreme", "Untouchable", "Sharp Mind",
        "Boss Slayer")


def gen_player_achievements() -> set[str]:
    return set(random.sample(base, random.randint(1, len(base) - 5)))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    print("All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}")
    print()
    print("Common achievements: "
          f"{set.intersection(alice, bob, charlie, dylan)}")
    print()
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(bob, dylan, alice)}")
    print(f"Only Dylan has: {dylan.difference(bob, charlie, alice)}")
    print()
    print(f"Alice is missing: {set(base).difference(alice)}")
    print(f"Bob is missing: {set(base).difference(bob)}")
    print(f"Charlie is missing: {set(base).difference(charlie)}")
    print(f"Dylan is missing: {set(base).difference(dylan)}")

# O Python usa chaves {} tanto para Dicionários quanto para Sets. Se você
# escrever {} no seu código, o Python vai achar que é um Dicionário vazio,
# pois os dicionários chegaram primeiro na linguagem! Para não haver confusão,
# a única forma de criar e exibir um set vazio em Python é usando a palavra
# set(). Mas assim que ele tem pelo menos um item, o Python passa a exibi-lo
# como {'Item'}.
