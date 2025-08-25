from fastapi import FastAPI
from app.api.routes.items import router as items_router
from app.api.routes.events import router as events_router
from app.db.models import Base
from app.db.session import engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Event-Driven Analytics API", version="0.1.0")

app.include_router(items_router, prefix="/api/items", tags=["items"])
app.include_router(events_router, prefix="/api/events", tags=["events"])

@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}