def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    match unit:
        case "packets":
            seed_type = f"{seed_type} seeds: {quantity} packets available"
        case "grams":
            seed_type = f"{seed_type} seeds: {quantity} grams total"
        case "area":
            seed_type = f"{seed_type} seeds: covers {quantity} square meters"
        case _:
            seed_type = "Unknown unit type"
    print(seed_type)
