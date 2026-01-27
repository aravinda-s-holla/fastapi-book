from sqlalchemy import Identity, Integer, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import False_

from pen.database import Base


class Pen(Base):
    __tablename__ = "pen_items"

    id: Mapped[int] = mapped_column(
        Integer,
        index=True,
        primary_key=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    brand: Mapped[str] = mapped_column(String(255), nullable=False)
    price: Mapped[float] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)
