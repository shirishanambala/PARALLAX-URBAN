"""
Event and Incident API Routes for PARALLAX-URBAN
Provides endpoints for event and incident management
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

from ..services.event_service import EventService

router = APIRouter(prefix="/api/events", tags=["Events"])

# Initialize event service
event_service = EventService()


class EventLocation(BaseModel):
    name: str
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


class EventCreate(BaseModel):
    event_type: str = Field(..., description="Event type: festival, public_event, religious, emergency, road_closure, etc.")
    name: str = Field(..., description="Event name")
    description: str = Field(..., description="Event description")
    location: EventLocation
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    expected_attendance: Optional[str] = None
    affected_roads: Optional[list] = []
    verification_status: Optional[str] = "unverified"
    provenance: Optional[str] = "manual_entry"
    event_status: Optional[str] = "upcoming"


class EventUpdate(BaseModel):
    event_type: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    location: Optional[EventLocation] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    expected_attendance: Optional[str] = None
    affected_roads: Optional[list] = None
    verification_status: Optional[str] = None
    provenance: Optional[str] = None
    event_status: Optional[str] = None


@router.get("/")
async def get_events():
    """
    Get all events

    Returns:
        All events with metadata and categories
    """
    result = event_service.get_events()
    return result


@router.get("/overview")
async def get_events_overview():
    """
    Get events overview with data source information

    Returns:
        Events data source status and overview
    """
    result = event_service.get_events_overview()
    return result


@router.get("/{event_id}")
async def get_event_by_id(event_id: str):
    """
    Get event by ID

    Args:
        event_id: Event identifier

    Returns:
        Event details
    """
    result = event_service.get_event_by_id(event_id)

    if not result["success"]:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    return result


@router.post("/", response_model=dict)
async def create_event(event_data: EventCreate):
    """
    Create a new event (manual entry)

    Args:
        event_data: Event data

    Returns:
        Created event
    """
    result = event_service.add_event(event_data.dict())

    if not result["success"]:
        raise HTTPException(
            status_code=400,
            detail=result["error"]
        )

    return result


@router.put("/{event_id}", response_model=dict)
async def update_event(event_id: str, event_data: EventUpdate):
    """
    Update an existing event

    Args:
        event_id: Event identifier
        event_data: Updated event data

    Returns:
        Updated event
    """
    # Filter out None values
    update_data = {k: v for k, v in event_data.dict().items() if v is not None}

    result = event_service.update_event(event_id, update_data)

    if not result["success"]:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    return result


@router.delete("/{event_id}", response_model=dict)
async def delete_event(event_id: str):
    """
    Delete an event

    Args:
        event_id: Event identifier

    Returns:
        Success or error
    """
    result = event_service.delete_event(event_id)

    if not result["success"]:
        raise HTTPException(
            status_code=400,
            detail=result["error"]
        )

    return result
