from datetime import datetime
from sqlite3 import Date

from sqlalchemy import Boolean, Integer, String, Text, DateTime
from sqlalchemy.orm import mapped_column, Mapped

from eventhub.database.base import Base, TimestampMixin


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False, index=True,
    )
    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    role: Mapped[str] = mapped_column(
        String(10), nullable=False,
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True,
    )

    def verify_password(self, password: str) -> bool:
        # Placeholder for password verification logic
        # In a real application, use a secure hashing algorithm
        return self.hashed_password == password

class Event(Base, TimestampMixin):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    title: Mapped[str] = mapped_column(
        String(255), nullable=False, index=True
    )
    description: Mapped[str] = mapped_column(
        Text
    )
    location: Mapped[str] = mapped_column(
        String(255)
    )
    start_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )
    end_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )
    created_by: Mapped[int] = mapped_column(
        Integer, nullable=True
    )


class EventRegistration(Base, TimestampMixin):
    __tablename__ = "event_registrations"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    event_id: Mapped[int] = mapped_column(
        Integer, nullable=False
    )
    user_id: Mapped[int] = mapped_column(
        Integer, nullable=False
    )


class RefreshToken(Base, TimestampMixin):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    user_id: Mapped[int] = mapped_column(
        Integer, 
    )
    token_hash: Mapped[str] = mapped_column(
        Text
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
