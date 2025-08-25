from pydantic import BaseModel

class TrendingItem(BaseModel):
    id: int
    name: str
    description: str
    score: int