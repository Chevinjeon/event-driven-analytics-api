from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.db.repositories import ItemRepository
from app.schemas.item import ItemCreate, ItemRead, ItemUpdate

router = APIRouter()

@router.get("/", response_model=dict)
def list_items(
    db: Session = Depends(get_db),
    q: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    repo = ItemRepository(db)
    items, total = repo.list_items(q=q, limit=limit, offset=offset)
    return {"items": [ItemRead.model_validate({"id": i.id, "name": i.name, "description": i.description}) for i in items], "total": total, "limit": limit, "offset": offset}

@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    repo = ItemRepository(db)
    item = repo.get(item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return ItemRead.model_validate({"id": item.id, "name": item.name, "description": item.description})

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ItemRead)
def create_item(payload: ItemCreate, db: Session = Depends(get_db)):
    repo = ItemRepository(db)
    item = repo.create(payload)
    return ItemRead.model_validate({"id": item.id, "name": item.name, "description": item.description})

@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)):
    repo = ItemRepository(db)
    try:
        item = repo.update(item_id, payload)
    except Exception:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return ItemRead.model_validate({"id": item.id, "name": item.name, "description": item.description})

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    repo = ItemRepository(db)
    try:
        repo.delete(item_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return None