from typing import Optional
from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db.repositories import EventRepository
from app.schemas.event import EventCreate
from app.schemas.trending import TrendingItem
from app.core.errors import NotFoundError, ConflictError

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=dict)
def record_event(
    payload: EventCreate,
    db: Session = Depends(get_db),
    idempotency_key: Optional[str] = Header(default=None, alias="Idempotency-Key"),
):
    repo = EventRepository(db)
    try:
        ev = repo.record(payload, idempotency_key)
    except NotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    except ConflictError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return {"id": ev.id, "item_id": ev.item_id, "type": ev.type}

@router.get("/trending", response_model=list[TrendingItem])
def trending_items(
    db: Session = Depends(get_db),
    since_hours: int = Query(24, ge=1, le=720),
    top_k: int = Query(5, ge=1, le=100),
):
    erepo = EventRepository(db)
    rows = erepo.trending(since_hours=since_hours, top_k=top_k)
    out: list[TrendingItem] = []
    for item, score, _ in rows:
        out.append(TrendingItem(id=item.id, name=item.name, description=item.description, score=score))
    return out