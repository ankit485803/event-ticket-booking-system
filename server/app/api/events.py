from datetime import datetime
from fastapi import APIRouter, Depends, Query, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.database import get_database
from app.core.deps import get_current_user, require_admin
from app.schemas.event import EventCreateRequest, EventUpdateRequest, EventResponse
from app.services.event_service import EventService

router = APIRouter(prefix="/events", tags=["Events"])


def get_event_service(db: AsyncIOMotorDatabase = Depends(get_database)) -> EventService:
    return EventService(db)


@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    payload: EventCreateRequest,
    _: dict = Depends(require_admin),
    service: EventService = Depends(get_event_service),
):
    return await service.create_event(payload)


@router.get("", response_model=list[EventResponse])
async def get_upcoming_events(
    _: dict = Depends(get_current_user),
    service: EventService = Depends(get_event_service),
):
    return await service.list_upcoming_events()


@router.get("/search", response_model=list[EventResponse])
async def search_events(
    name: str | None = Query(default=None),
    venue: str | None = Query(default=None),
    category: str | None = Query(default=None),
    start_date: datetime | None = Query(default=None),
    end_date: datetime | None = Query(default=None),
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    _: dict = Depends(get_current_user),
    service: EventService = Depends(get_event_service),
):
    return await service.search_events(
        name=name,
        venue=venue,
        category=category,
        start_date=start_date,
        end_date=end_date,
        min_price=min_price,
        max_price=max_price,
    )


@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: str,
    payload: EventUpdateRequest,
    _: dict = Depends(require_admin),
    service: EventService = Depends(get_event_service),
):
    return await service.update_event(event_id, payload)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: str,
    _: dict = Depends(require_admin),
    service: EventService = Depends(get_event_service),
):
    await service.delete_event(event_id)
