from app.models import PantryItem, Recipe, RecipeIngredient
from app.schemas import IngredientMatch, RecipeMatchRead


def normalize_ingredient_name(name: str) -> str:
    return name.strip().lower()


def build_pantry_lookup(pantry_items: list[PantryItem]) -> dict[tuple[str, str], float]:
    pantry_lookup: dict[tuple[str, str], float] = {}

    for item in pantry_items:
        key = (normalize_ingredient_name(item.name), item.unit.strip().lower())
        pantry_lookup[key] = pantry_lookup.get(key, 0) + item.quantity

    return pantry_lookup


def match_recipe(
    recipe: Recipe,
    ingredients: list[RecipeIngredient],
    pantry_lookup: dict[tuple[str, str], float],
) -> RecipeMatchRead:
    available_ingredients: list[IngredientMatch] = []
    missing_ingredients: list[IngredientMatch] = []

    for ingredient in ingredients:
        key = (
            normalize_ingredient_name(ingredient.name),
            ingredient.unit.strip().lower(),
        )
        available_quantity = pantry_lookup.get(key, 0)
        ingredient_match = IngredientMatch(
            name=ingredient.name,
            required=ingredient.quantity_required,
            available=available_quantity,
            unit=ingredient.unit,
        )

        if available_quantity >= ingredient.quantity_required:
            available_ingredients.append(ingredient_match)
        else:
            missing_ingredients.append(ingredient_match)

    if not ingredients:
        match_percentage = 100
    else:
        match_percentage = round((len(available_ingredients) / len(ingredients)) * 100)

    return RecipeMatchRead(
        recipe_id=recipe.id,
        title=recipe.title,
        match_percentage=match_percentage,
        can_cook=len(missing_ingredients) == 0,
        available_ingredients=available_ingredients,
        missing_ingredients=missing_ingredients,
    )


def match_recipes(
    recipes: list[Recipe],
    ingredients_by_recipe_id: dict[int, list[RecipeIngredient]],
    pantry_items: list[PantryItem],
    only_cookable: bool = False,
    min_match: int = 0,
) -> list[RecipeMatchRead]:
    pantry_lookup = build_pantry_lookup(pantry_items)
    matches: list[RecipeMatchRead] = []

    for recipe in recipes:
        recipe_ingredients = ingredients_by_recipe_id.get(recipe.id, [])
        match = match_recipe(recipe, recipe_ingredients, pantry_lookup)

        if only_cookable and not match.can_cook:
            continue

        if match.match_percentage < min_match:
            continue

        matches.append(match)

    return sorted(matches, key=lambda match: match.match_percentage, reverse=True)
