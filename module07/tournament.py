#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory
from ex0.cards import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (NormalStrategy, AggressiveStrategy, DefensiveStrategy,
                 BattleStrategy, InvalidStrategyError)


def tournament(opponents: list[tuple[Creature, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(len(opponents), "opponents involved")

    try:
        for i in range(len(opponents)):
            current_player, current_strategy = opponents[i]
            for j in range(i + 1, len(opponents)):
                print()
                print("* Battle *")
                player, strategy = opponents[j]
                print(current_player.describe())
                print("vs.")
                print(player.describe())
                print("now fight!")
                current_strategy.act(current_player)
                strategy.act(player)
    except InvalidStrategyError as e:
        print(e)


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()
    normal = NormalStrategy()
    agressive = AggressiveStrategy()
    defensive = DefensiveStrategy()
    opponents: list[tuple[Creature, BattleStrategy]] = []
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    flameling = flame_factory.create_base()
    sproutling = heal_factory.create_base()
    opponents.append((flameling, normal))
    opponents.append((sproutling, defensive))
    tournament(opponents)
    print()
    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    opponents = []
    opponents.append((flame_factory.create_base(), agressive))
    opponents.append((heal_factory.create_base(), defensive))
    tournament(opponents)
    print()
    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    opponents = []
    opponents.append((aqua_factory.create_base(), normal))
    opponents.append((heal_factory.create_base(), defensive))
    opponents.append((transform_factory.create_base(), agressive))
    tournament(opponents)
