from sqlalchemy.exc import MultipleResultsFound
from sqlalchemy.ext.asyncio import AsyncSession

from eventhub.exec.domain import DataIntegrityError, InvalidCredentialsError
from eventhub.models import User, RefreshToken
from eventhub.repos.users import UserRepo
from eventhub.repos.tokens import TokenRepo
from eventhub.utils.hashing import TokenHasher, generate_token
from eventhub.core.security.jwt import create_access_token

from .dtos import LoginDTO
from .schemas import LoginResponse


class LoginService:
    def __init__(self, db: AsyncSession):
        self.user_repo = UserRepo(db)
        self.token_repo = TokenRepo(db)


    async def _get_user(self, dto: LoginDTO) -> User:
        try:
            user = await self.user_repo.get_by_email(dto.email)
        except MultipleResultsFound as e:
            raise DataIntegrityError(
                f"Multiple users found with email {dto.email}"
            )

        if not user or not user.verify_password(dto.password):
            raise InvalidCredentialsError("Invalid email or password")

        return user

    async def _get_token(self, user: User) -> RefreshToken:
        refresh_token = await self.token_repo.create_refresh_token(
            user.id,
            TokenHasher.hash_token(generate_token())
        )
        return refresh_token

    async def authenticate(self, dto: LoginDTO) -> LoginResponse:
        user = await self._get_user(dto)
        token = await self._get_token(user)
        return LoginResponse(
            **dict(
                access_token=create_access_token(user.id, scope="user"),
                refresh_token=token.token_hash
            )
        )
