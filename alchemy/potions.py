#!/usr/bin/env python3

from alchemy.elements import create_air, create_earth


def healing_potion() -> str:
    return ("Healing potion brewed with "
            f"’{create_earth()}’ and ’{create_air()}'")
