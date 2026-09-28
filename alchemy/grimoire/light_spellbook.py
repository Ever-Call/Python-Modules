def light_spell_allowed_ingredients() -> list:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str):
    result = validate_ingredients(ingredients)
    if "VALID" in result and "INVALID" not in result:
        return f"Spell record: {result}"
    return f"Spell reject: {result}"


def validate_ingredients(ingredients: str) -> str:
    for allowed_ing in light_spell_allowed_ingredients():
        if allowed_ing in ingredients.lower():
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
