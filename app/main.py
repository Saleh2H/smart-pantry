from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session

from app.config import settings
from app.database import create_db_and_tables, engine
from app.routers import auth, pantry, recipes
from app.seed import seed_default_recipes


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    create_db_and_tables()
    with Session(engine) as session:
        seed_default_recipes(session)
    yield


app = FastAPI(title=settings.project_name, lifespan=lifespan)
app.include_router(auth.router)
app.include_router(pantry.router)
app.include_router(recipes.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "project": settings.project_name}
