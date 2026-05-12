from datetime import date, datetime

from sqlmodel import SQLModel


class PantryItemCreate(SQLModel):
    name: str
    quantity: float
    unit: str
    expiry_date: date | None = None


class PantryItemRead(SQLModel):
    id: int
    user_id: int
    name: str
    quantity: float
    unit: str
    expiry_date: date | None
    created_at: datetime
    updated_at: datetime


class PantryItemUpdate(SQLModel):
    name: str | None = None
    quantity: float | None = None
    unit: str | None = None
    expiry_date: date | None = None
