from pydantic import BaseModel
from typing import Generic, TypeVar

T = TypeVar('T')


class BaseError(BaseModel):
    field: str | None = None
    message: str
    error_code: str | None = None


class BaseResponse(BaseModel):
    message: str
    success: bool = True
    data: T | None = None
    errors: list[BaseError] | None = None
    status_code: int | None = None
