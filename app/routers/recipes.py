from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, or_, select

from app.database import get_session
from app.models import PantryItem, Recipe, RecipeIngredient, User
from app.schemas import RecipeCreate, RecipeMatchRead, RecipeRead, RecipeUpdate
from app.services.auth_service import get_current_user
from app.services.recipe_matcher import match_recipes


router = APIRouter(prefix="/recipes", tags=["recipes"])


def recipe_to_read(recipe: Recipe, session: Session) -> RecipeRead:
    ingredients = session.exec(
        select(RecipeIngredient).where(RecipeIngredient.recipe_id == recipe.id)
    ).all()

    return RecipeRead(
        id=recipe.id,
        user_id=recipe.user_id,
        title=recipe.title,
        description=recipe.description,
        instructions=recipe.instructions,
        prep_time_minutes=recipe.prep_time_minutes,
        created_at=recipe.created_at,
        ingredients=list(ingredients),
    )


def get_visible_recipe(
    recipe_id: int,
    current_user: User,
    session: Session,
) -> Recipe:
    recipe = session.exec(
        select(Recipe).where(
            Recipe.id == recipe_id,
            or_(Recipe.user_id == None, Recipe.user_id == current_user.id),
        )
    ).first()

    if recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found",
        )

    return recipe


def get_owned_recipe(
    recipe_id: int,
    current_user: User,
    session: Session,
) -> Recipe:
    recipe = session.exec(
        select(Recipe).where(
            Recipe.id == recipe_id,
            Recipe.user_id == current_user.id,
        )
    ).first()

    if recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found",
        )

    return recipe


@router.post("", response_model=RecipeRead, status_code=status.HTTP_201_CREATED)
def create_recipe(
    recipe_data: RecipeCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> RecipeRead:
    recipe = Recipe(
        user_id=current_user.id,
        title=recipe_data.title,
        description=recipe_data.description,
        instructions=recipe_data.instructions,
        prep_time_minutes=recipe_data.prep_time_minutes,
    )

    session.add(recipe)
    session.commit()
    session.refresh(recipe)

    for ingredient_data in recipe_data.ingredients:
        ingredient = RecipeIngredient(
            recipe_id=recipe.id,
            name=ingredient_data.name,
            quantity_required=ingredient_data.quantity_required,
            unit=ingredient_data.unit,
        )
        session.add(ingredient)

    session.commit()
    session.refresh(recipe)

    return recipe_to_read(recipe, session)


@router.get("", response_model=list[RecipeRead])
def list_recipes(
    title: str | None = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> list[RecipeRead]:
    statement = select(Recipe).where(
        or_(Recipe.user_id == None, Recipe.user_id == current_user.id)
    )

    if title:
        statement = statement.where(Recipe.title.contains(title))

    recipes = session.exec(statement).all()
    return [recipe_to_read(recipe, session) for recipe in recipes]


@router.get("/match", response_model=list[RecipeMatchRead])
def match_available_recipes(
    only_cookable: bool = False,
    min_match: int = Query(default=0, ge=0, le=100),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> list[RecipeMatchRead]:
    recipes = session.exec(
        select(Recipe).where(
            or_(Recipe.user_id == None, Recipe.user_id == current_user.id)
        )
    ).all()
    pantry_items = session.exec(
        select(PantryItem).where(PantryItem.user_id == current_user.id)
    ).all()
    ingredients = session.exec(select(RecipeIngredient)).all()

    visible_recipe_ids = {recipe.id for recipe in recipes}
    ingredients_by_recipe_id: dict[int, list[RecipeIngredient]] = {}

    for ingredient in ingredients:
        if ingredient.recipe_id not in visible_recipe_ids:
            continue

        ingredients_by_recipe_id.setdefault(ingredient.recipe_id, []).append(ingredient)

    return match_recipes(
        recipes=list(recipes),
        ingredients_by_recipe_id=ingredients_by_recipe_id,
        pantry_items=list(pantry_items),
        only_cookable=only_cookable,
        min_match=min_match,
    )


@router.get("/{recipe_id}", response_model=RecipeRead)
def read_recipe(
    recipe_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> RecipeRead:
    recipe = get_visible_recipe(recipe_id, current_user, session)
    return recipe_to_read(recipe, session)


@router.patch("/{recipe_id}", response_model=RecipeRead)
def update_recipe(
    recipe_id: int,
    recipe_data: RecipeUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> RecipeRead:
    recipe = get_owned_recipe(recipe_id, current_user, session)
    update_data = recipe_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(recipe, field, value)

    session.add(recipe)
    session.commit()
    session.refresh(recipe)

    return recipe_to_read(recipe, session)


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(
    recipe_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> None:
    recipe = get_owned_recipe(recipe_id, current_user, session)
    ingredients = session.exec(
        select(RecipeIngredient).where(RecipeIngredient.recipe_id == recipe.id)
    ).all()

    for ingredient in ingredients:
        session.delete(ingredient)

    session.delete(recipe)
    session.commit()
