import stat
from fastapi import APIRouter, HTTPException, status, Depends, Request
from sqlalchemy.orm import Session
from typing import List

from planner.database.connection import get_db
from planner.models.events import Event
from planner.schema.event import EventCreate, EventRead


event_router = APIRouter(prefix="/v1")


@event_router.get("/", response_model=List[EventRead], status_code=status.HTTP_200_OK)
async def all_events(db: Session = Depends(get_db)) -> List[EventRead]:
    return db.query(Event).all()


@event_router.get("/{id}", response_model=EventRead, status_code=status.HTTP_200_OK)
async def retrieve_event(id: int, db: Session = Depends(get_db)) -> EventRead:
    event = db.query(Event).filter(Event.id == id).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )

    return event


@event_router.post("/new", response_model=EventRead, status_code=status.HTTP_201_CREATED)
async def create_event(request: Request, payload: EventCreate, db: Session = Depends(get_db)) -> EventRead:
    event = Event(**payload.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@event_router.delete("/{id}", status_code=status.HTTP_200_OK)
async def delete_event(id: int, db: Session = Depends(get_db)) -> dict:
    event = db.query(Event).filter(Event.id == id).delete()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )

    db.commit()
    return {"detail": "Event deleted successfully"}


@event_router.delete("/all", status_code=status.HTTP_204_NO_CONTENT)
async def delete_all_events(db: Session = Depends(get_db)) -> None:
    db.query(Event).delete()
    db.commit()
    return None
