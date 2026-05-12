from datetime import date, datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import PantryItem, User
from app.schemas import PantryItemCreate, PantryItemRead, PantryItemUpdate
from app.services.auth_service import get_current_user


router = APIRouter(prefix="/pantry", tags=["pantry"])


def get_user_pantry_item(
    item_id: int,
    current_user: User,
    session: Session,
) -> PantryItem:
    item = session.exec(
        select(PantryItem).where(
            PantryItem.id == item_id,
            PantryItem.user_id == current_user.id,
        )
    ).first()

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pantry item not found",
        )

    return item


@router.post(
    "/items",
    response_model=PantryItemRead,
    status_code=status.HTTP_201_CREATED,
)
def create_pantry_item(
    item_data: PantryItemCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> PantryItem:
    item = PantryItem(
        user_id=current_user.id,
        name=item_data.name,
        quantity=item_data.quantity,
        unit=item_data.unit,
        expiry_date=item_data.expiry_date,
    )

    session.add(item)
    session.commit()
    session.refresh(item)

    return item


@router.get("/items", response_model=list[PantryItemRead])
def list_pantry_items(
    name: str | None = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> list[PantryItem]:
    statement = select(PantryItem).where(PantryItem.user_id == current_user.id)

    if name:
        statement = statement.where(PantryItem.name.contains(name))

    return list(session.exec(statement).all())


@router.get("/items/{item_id}", response_model=PantryItemRead)
def read_pantry_item(
    item_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> PantryItem:
    return get_user_pantry_item(item_id, current_user, session)


@router.patch("/items/{item_id}", response_model=PantryItemRead)
def update_pantry_item(
    item_id: int,
    item_data: PantryItemUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> PantryItem:
    item = get_user_pantry_item(item_id, current_user, session)
    update_data = item_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(item, field, value)

    item.updated_at = datetime.now(timezone.utc)
    session.add(item)
    session.commit()
    session.refresh(item)

    return item


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pantry_item(
    item_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> None:
    item = get_user_pantry_item(item_id, current_user, session)

    session.delete(item)
    session.commit()


@router.get("/expiring-soon", response_model=list[PantryItemRead])
def list_expiring_soon_items(
    days: int = Query(default=7, ge=0),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> list[PantryItem]:
    today = date.today()
    end_date = today + timedelta(days=days)

    statement = select(PantryItem).where(
        PantryItem.user_id == current_user.id,
        PantryItem.expiry_date >= today,
        PantryItem.expiry_date <= end_date,
    )

    return list(session.exec(statement).all())
