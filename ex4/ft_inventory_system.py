#!/usr/bin/env python3

import sys


def parse_inventory() -> None:
    inventory = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")
        if len(parts) != 2 or not parts[0] or not parts[1]:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue
        try:
            inventory.update({parts[0]: int(parts[1])})
        except ValueError as e:
            print(f"Quantity error for '{parts[0]}': {e}")
    if not inventory:
        print("The inventory is empty")
        return
    keys = inventory.keys()
    abundant_item = ""
    least_abundant_item = ""
    total_items = sum(inventory.values())
    print("Got inventory:", inventory)
    print("Item list:", list(keys))
    print(f"Total quantity of the {len(keys)} items: {total_items}")
    for key in keys:
        pct = round(100 * (inventory[key] / total_items)
                    if total_items > 0 else 0.0, 1)
        print(f"Item {key} represents {pct}%")
        if not abundant_item:
            abundant_item = key
            least_abundant_item = key
        if inventory[abundant_item] < inventory[key]:
            abundant_item = key
        if inventory[least_abundant_item] > inventory[key]:
            least_abundant_item = key
    print(f"Item most abundant: {abundant_item} "
          f"with quantity {inventory[abundant_item]}")
    print(f"Item least abundant: {least_abundant_item} "
          f"with quantity {inventory[least_abundant_item]}")
    inventory.update({"magic_item": 1})
    print("Updated inventory:", inventory)


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    parse_inventory()
