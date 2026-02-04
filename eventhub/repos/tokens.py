from datetime import datetime, timedelta, timezone

from eventhub.models import RefreshToken

from .base import BaseRepo


class TokenRepo(BaseRepo):
    def __init__(self, db):
        super().__init__(db, RefreshToken)

    async def create_refresh_token(self, user_id: int, hashed_token: str) -> RefreshToken:
        now = datetime.now(tz=timezone.utc)
        refresh_token = self.model(
            user_id=user_id, 
            token_hash=hashed_token,
            expires_at=now + timedelta(days=7))
        self.db.add(refresh_token)
        await self.db.commit()
        await self.db.refresh(refresh_token)
        return refresh_token