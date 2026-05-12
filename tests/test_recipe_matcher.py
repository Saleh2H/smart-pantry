from datetime import datetime, timezone

from app.models import PantryItem, Recipe, RecipeIngredient
from app.services.recipe_matcher import build_pantry_lookup, match_recipe


def test_recipe_is_cookable_when_user_has_enough_ingredients() -> None:
    recipe = Recipe(
        id=1,
        user_id=None,
        title="Omelette",
        description="Egg omelette.",
        instructions="Cook eggs.",
        prep_time_minutes=10,
        created_at=datetime.now(timezone.utc),
    )
    ingredients = [
        RecipeIngredient(
            id=1,
            recipe_id=1,
            name="egg",
            quantity_required=2,
            unit="piece",
        )
    ]
    pantry_items = [
        PantryItem(id=1, user_id=1, name="Egg", quantity=2, unit="piece")
    ]

    match = match_recipe(recipe, ingredients, build_pantry_lookup(pantry_items))

    assert match.can_cook is True
    assert match.match_percentage == 100
    assert match.missing_ingredients == []


def test_recipe_is_not_cookable_when_ingredient_is_missing() -> None:
    recipe = Recipe(
        id=1,
        user_id=None,
        title="Omelette",
        description="Egg omelette.",
        instructions="Cook eggs.",
        prep_time_minutes=10,
        created_at=datetime.now(timezone.utc),
    )
    ingredients = [
        RecipeIngredient(
            id=1,
            recipe_id=1,
            name="egg",
            quantity_required=2,
            unit="piece",
        ),
        RecipeIngredient(
            id=2,
            recipe_id=1,
            name="milk",
            quantity_required=100,
            unit="ml",
        ),
    ]
    pantry_items = [
        PantryItem(id=1, user_id=1, name="Egg", quantity=2, unit="piece")
    ]

    match = match_recipe(recipe, ingredients, build_pantry_lookup(pantry_items))

    assert match.can_cook is False
    assert match.missing_ingredients[0].name == "milk"
    assert match.missing_ingredients[0].available == 0


def test_match_percentage_is_calculated_correctly() -> None:
    recipe = Recipe(
        id=1,
        user_id=None,
        title="Garlic Rice",
        description="Rice with garlic.",
        instructions="Cook rice with garlic.",
        prep_time_minutes=15,
        created_at=datetime.now(timezone.utc),
    )
    ingredients = [
        RecipeIngredient(
            id=1,
            recipe_id=1,
            name="rice",
            quantity_required=2,
            unit="cup",
        ),
        RecipeIngredient(
            id=2,
            recipe_id=1,
            name="garlic",
            quantity_required=4,
            unit="clove",
        )
    ]
    pantry_items = [
        PantryItem(id=1, user_id=1, name="Rice", quantity=1, unit="cup"),
        PantryItem(id=2, user_id=1, name="rice", quantity=1, unit="cup"),
    ]

    match = match_recipe(recipe, ingredients, build_pantry_lookup(pantry_items))

    assert match.match_percentage == 50
    assert match.can_cook is False
    assert match.available_ingredients[0].available == 2
