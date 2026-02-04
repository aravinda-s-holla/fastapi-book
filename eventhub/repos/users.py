from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseRepo

from eventhub.models import User


class UserRepo(BaseRepo):
    def __init__(self, db: AsyncSession):
        super().__init__(db, User)

    async def get_by_email(self, email: str) -> User:
        model = self.model
        stmt = select(model).where(model.email == email)
        result = await self.db.scalars(stmt)
        return result.one_or_none()
    
    


