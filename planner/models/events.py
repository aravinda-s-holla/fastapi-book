from sqlalchemy import Integer, String, JSON
from sqlalchemy.orm import Mapped, mapped_column


from planner.database.connection import Base


class Event(Base):

    __tablename__ = "events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    image: Mapped[str] = mapped_column(String(500), nullable=False) 
    description: Mapped[str] = mapped_column(String, nullable=True)
    
    tags: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
