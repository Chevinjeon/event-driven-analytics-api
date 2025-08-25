from typing import Optional, Tuple
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from sqlalchemy import select, func, desc, case

from app.db.models import Item, Event
from app.schemas.item import ItemCreate, ItemUpdate
from app.schemas.event import EventCreate
from app.core.errors import NotFoundError, ConflictError

class ItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_items(self, q: Optional[str], limit: int, offset: int) -> Tuple[list[Item], int]:
        stmt = select(Item)
        count_stmt = select(func.count()).select_from(Item)
        if q:
            like = f"%{q}%"
            stmt = stmt.where(Item.name.like(like))
            count_stmt = count_stmt.where(Item.name.like(like))
        total = self.db.execute(count_stmt).scalar_one()
        items = self.db.execute(stmt.order_by(Item.id).limit(limit).offset(offset)).scalars().all()
        return items, total

    def get(self, item_id: int) -> Optional[Item]:
        return self.db.get(Item, item_id)

    def create(self, payload: ItemCreate) -> Item:
        item = Item(name=payload.name, description=payload.description or "")
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def update(self, item_id: int, payload: ItemUpdate) -> Item:
        item = self.get(item_id)
        if item is None:
            raise NotFoundError("Item not found")
        if payload.name is not None:
            item.name = payload.name
        if payload.description is not None:
            item.description = payload.description
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item_id: int) -> None:
        item = self.get(item_id)
        if item is None:
            raise NotFoundError("Item not found")
        self.db.delete(item)
        self.db.commit()

class EventRepository:
    def __init__(self, db: Session):
        self.db = db

    def record(self, payload: EventCreate, idempotency_key: Optional[str]) -> Event:
        if idempotency_key:
            existing = self.db.execute(select(Event).where(Event.idempotency_key == idempotency_key)).scalar_one_or_none()
            if existing:
                return existing
        item = self.db.get(Item, payload.item_id)
        if item is None:
            raise NotFoundError("Item not found")
        if payload.type not in ("view", "purchase"):
            raise ConflictError("Invalid event type")
        ev = Event(item_id=payload.item_id, type=payload.type, idempotency_key=idempotency_key)
        self.db.add(ev)
        self.db.commit()
        self.db.refresh(ev)
        return ev

    def trending(self, since_hours: int, top_k: int) -> list[tuple[Item, int, datetime]]:
        now = datetime.now(timezone.utc)
        window_start = now - timedelta(hours=since_hours)

        # Use the correct case syntax for SQLAlchemy
        score_case = func.sum(
            case(
                (Event.type == "purchase", 3),
                else_=1
            )
        )

        stmt = (
            select(Item, score_case.label("score"), func.max(Event.ts).label("latest_ts"))
            .join(Event, Event.item_id == Item.id)
            .where(Event.ts >= window_start)
            .group_by(Item.id)
            .order_by(desc("score"), desc("latest_ts"))
            .limit(top_k)
        )
        rows = self.db.execute(stmt).all()
        return [(row[0], int(row[1]), row[2]) for row in rows] 
