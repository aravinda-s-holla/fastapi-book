from datetime import datetime

from sqlalchemy import DateTime, func, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class TimestampMixin:
   __abstract__ = True

   created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
   )
   updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        onupdate=func.now()
   )

class SoftDeleteMixin:
     __abstract__ = True

     deleted_at: Mapped[datetime | None] = mapped_column(
            DateTime(timezone=True),
            nullable=True
     )


from eventhub.models import *
