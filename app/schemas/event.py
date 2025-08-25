from pydantic import BaseModel, Field

class EventCreate(BaseModel):
    item_id: int = Field(..., ge=1)
    type: str = Field(..., pattern="^(view|purchase)$")