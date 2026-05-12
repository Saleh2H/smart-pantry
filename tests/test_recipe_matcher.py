from datetime import datetime, timezone
import unittest

from app.models import PantryItem, Recipe, RecipeIngredient
from app.services.recipe_matcher import build_pantry_lookup, match_recipe


class RecipeMatcherTestCase(unittest.TestCase):
    def test_match_recipe_tracks_available_and_missing_ingredients(self) -> None:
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
            PantryItem(
                id=1,
                user_id=1,
                name="Egg",
                quantity=2,
                unit="piece",
            )
        ]

        match = match_recipe(recipe, ingredients, build_pantry_lookup(pantry_items))

        self.assertEqual(match.recipe_id, 1)
        self.assertEqual(match.match_percentage, 50)
        self.assertIs(match.can_cook, False)
        self.assertEqual(match.available_ingredients[0].name, "egg")
        self.assertEqual(match.missing_ingredients[0].name, "milk")

    def test_match_recipe_aggregates_same_pantry_item_name_and_unit(self) -> None:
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
            )
        ]
        pantry_items = [
            PantryItem(id=1, user_id=1, name="Rice", quantity=1, unit="cup"),
            PantryItem(id=2, user_id=1, name="rice", quantity=1, unit="cup"),
        ]

        match = match_recipe(recipe, ingredients, build_pantry_lookup(pantry_items))

        self.assertEqual(match.match_percentage, 100)
        self.assertIs(match.can_cook, True)
        self.assertEqual(match.available_ingredients[0].available, 2)
