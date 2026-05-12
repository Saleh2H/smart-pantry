from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Recipe(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int | None = Field(default=None, foreign_key="user.id", index=True)
    title: str = Field(index=True)
    description: str
    instructions: str
    prep_time_minutes: int
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class RecipeIngredient(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    recipe_id: int = Field(foreign_key="recipe.id", index=True)
    name: str = Field(index=True)
    quantity_required: float
    unit: str
