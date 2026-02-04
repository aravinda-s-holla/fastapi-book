from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from eventhub.database.base import Base


class BaseRepo:
    def __init__(self, db: AsyncSession, model: Base):
        self.db = db
        self.model = model