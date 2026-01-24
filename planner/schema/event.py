from pydantic import BaseModel, ConfigDict
from typing import Optional




class EventBase(BaseModel):
    title: str
    image: str
    description: str
    tags: list[str]
    location: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Community Cleanup Day",
                "image": "https://example.com/images/cleanup.jpg",
                "description": "Join us for a day of community service as we clean up our local park.",
                "tags": ["community", "cleanup", "volunteering"],
                "location": "Central Park, New York, NY"
            }
        }
    )


class EventCreate(EventBase):
    pass


class EventRead(EventBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class EventUpdate(BaseModel):
    title: Optional[str] = None
    image: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[list[str]] = None
    location: Optional[str] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Updated Event Title",
                "image": "https://example.com/images/updated_image.jpg",
                "description": "This is an updated description for the event.",
                "tags": ["updated", "event"],
                "location": "Updated Location, City, State"
            }
        }
    )
