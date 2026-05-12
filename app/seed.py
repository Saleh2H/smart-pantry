from sqlmodel import Session, select

from app.models import Recipe, RecipeIngredient


DEFAULT_RECIPES = [
    {
        "title": "Tomato Pasta",
        "description": "A simple pasta with tomato sauce.",
        "instructions": "Boil pasta. Cook tomato with garlic and oil. Mix pasta with sauce and serve.",
        "prep_time_minutes": 25,
        "ingredients": [
            {"name": "pasta", "quantity_required": 200, "unit": "g"},
            {"name": "tomato", "quantity_required": 2, "unit": "piece"},
            {"name": "garlic", "quantity_required": 2, "unit": "clove"},
            {"name": "olive oil", "quantity_required": 1, "unit": "tbsp"},
        ],
    },
    {
        "title": "Egg Fried Rice",
        "description": "Quick fried rice with egg and vegetables.",
        "instructions": "Scramble eggs. Add cooked rice and vegetables. Stir fry with soy sauce.",
        "prep_time_minutes": 20,
        "ingredients": [
            {"name": "rice", "quantity_required": 1.5, "unit": "cup"},
            {"name": "egg", "quantity_required": 2, "unit": "piece"},
            {"name": "mixed vegetables", "quantity_required": 0.5, "unit": "cup"},
            {"name": "soy sauce", "quantity_required": 1, "unit": "tbsp"},
        ],
    },
    {
        "title": "Chicken Salad",
        "description": "Light salad with cooked chicken and fresh vegetables.",
        "instructions": "Slice cooked chicken. Chop vegetables. Mix everything with lemon juice and olive oil.",
        "prep_time_minutes": 15,
        "ingredients": [
            {"name": "chicken breast", "quantity_required": 150, "unit": "g"},
            {"name": "lettuce", "quantity_required": 2, "unit": "cup"},
            {"name": "cucumber", "quantity_required": 1, "unit": "piece"},
            {"name": "lemon juice", "quantity_required": 1, "unit": "tbsp"},
        ],
    },
    {
        "title": "Vegetable Soup",
        "description": "Warm soup with simple vegetables.",
        "instructions": "Chop vegetables. Simmer with water or stock until soft. Season and serve.",
        "prep_time_minutes": 35,
        "ingredients": [
            {"name": "carrot", "quantity_required": 2, "unit": "piece"},
            {"name": "potato", "quantity_required": 2, "unit": "piece"},
            {"name": "onion", "quantity_required": 1, "unit": "piece"},
            {"name": "vegetable stock", "quantity_required": 4, "unit": "cup"},
        ],
    },
    {
        "title": "Pancakes",
        "description": "Simple breakfast pancakes.",
        "instructions": "Mix flour, milk, egg, and baking powder. Cook small portions in a pan until golden.",
        "prep_time_minutes": 20,
        "ingredients": [
            {"name": "flour", "quantity_required": 1, "unit": "cup"},
            {"name": "milk", "quantity_required": 1, "unit": "cup"},
            {"name": "egg", "quantity_required": 1, "unit": "piece"},
            {"name": "baking powder", "quantity_required": 1, "unit": "tsp"},
        ],
    },
    {
        "title": "Tuna Sandwich",
        "description": "Fast sandwich with tuna and vegetables.",
        "instructions": "Mix tuna with mayonnaise. Add lettuce and tomato between bread slices.",
        "prep_time_minutes": 10,
        "ingredients": [
            {"name": "tuna", "quantity_required": 1, "unit": "can"},
            {"name": "bread", "quantity_required": 2, "unit": "slice"},
            {"name": "mayonnaise", "quantity_required": 1, "unit": "tbsp"},
            {"name": "lettuce", "quantity_required": 1, "unit": "leaf"},
        ],
    },
    {
        "title": "Garlic Rice",
        "description": "Simple rice flavored with garlic.",
        "instructions": "Cook garlic in oil. Add cooked rice and stir until hot and fragrant.",
        "prep_time_minutes": 15,
        "ingredients": [
            {"name": "rice", "quantity_required": 2, "unit": "cup"},
            {"name": "garlic", "quantity_required": 4, "unit": "clove"},
            {"name": "oil", "quantity_required": 1, "unit": "tbsp"},
            {"name": "salt", "quantity_required": 0.5, "unit": "tsp"},
        ],
    },
    {
        "title": "Omelette",
        "description": "Classic egg omelette with onion and tomato.",
        "instructions": "Beat eggs. Add chopped onion and tomato. Cook in a pan until set.",
        "prep_time_minutes": 12,
        "ingredients": [
            {"name": "egg", "quantity_required": 2, "unit": "piece"},
            {"name": "onion", "quantity_required": 0.5, "unit": "piece"},
            {"name": "tomato", "quantity_required": 1, "unit": "piece"},
            {"name": "oil", "quantity_required": 1, "unit": "tsp"},
        ],
    },
]


def seed_default_recipes(session: Session) -> None:
    for recipe_data in DEFAULT_RECIPES:
        existing_recipe = session.exec(
            select(Recipe).where(
                Recipe.title == recipe_data["title"],
                Recipe.user_id == None,
            )
        ).first()

        if existing_recipe is not None:
            continue

        recipe = Recipe(
            user_id=None,
            title=recipe_data["title"],
            description=recipe_data["description"],
            instructions=recipe_data["instructions"],
            prep_time_minutes=recipe_data["prep_time_minutes"],
        )
        session.add(recipe)
        session.commit()
        session.refresh(recipe)

        for ingredient_data in recipe_data["ingredients"]:
            ingredient = RecipeIngredient(
                recipe_id=recipe.id,
                name=ingredient_data["name"],
                quantity_required=ingredient_data["quantity_required"],
                unit=ingredient_data["unit"],
            )
            session.add(ingredient)

        session.commit()
