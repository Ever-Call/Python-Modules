#!/usr/bin/env python3

def main() -> None:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    print("Testing record dark spell:",
          dark_spell_record('Black Hole', 'shadow, frogs and bats'))


if __name__ == "__main__":
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
