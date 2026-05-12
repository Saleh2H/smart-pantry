from datetime import datetime

from sqlmodel import Field, SQLModel


class RecipeIngredientCreate(SQLModel):
    name: str
    quantity_required: float
    unit: str


class RecipeIngredientRead(SQLModel):
    id: int
    recipe_id: int
    name: str
    quantity_required: float
    unit: str


class RecipeCreate(SQLModel):
    title: str
    description: str
    instructions: str
    prep_time_minutes: int
    ingredients: list[RecipeIngredientCreate] = Field(default_factory=list)


class RecipeRead(SQLModel):
    id: int
    user_id: int | None
    title: str
    description: str
    instructions: str
    prep_time_minutes: int
    created_at: datetime
    ingredients: list[RecipeIngredientRead] = Field(default_factory=list)


class RecipeUpdate(SQLModel):
    title: str | None = None
    description: str | None = None
    instructions: str | None = None
    prep_time_minutes: int | None = None


class IngredientMatch(SQLModel):
    name: str
    required: float
    available: float
    unit: str


class RecipeMatchRead(SQLModel):
    recipe_id: int
    title: str
    match_percentage: int
    can_cook: bool
    available_ingredients: list[IngredientMatch] = Field(default_factory=list)
    missing_ingredients: list[IngredientMatch] = Field(default_factory=list)
