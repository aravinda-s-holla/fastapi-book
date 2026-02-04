from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from eventhub.core.base.controller import BaseResponse
from eventhub.database.conn import yield_db
from eventhub.exec.domain import DataIntegrityError, InvalidCredentialsError

from .schemas import LoginRequest, LoginResponse
from .services import LoginService


auth_router = APIRouter(prefix="/auth")



@auth_router.post("/login")
async def login(
    payload: LoginRequest,
    login_service=Depends(lambda db=Depends(yield_db): LoginService(db))):
    try:
        response: LoginResponse = await login_service.authenticate(payload)
        data = response
        return BaseResponse(
            message="login successful",
            data=data,
            status_code=status.HTTP_200_OK
        )
    except InvalidCredentialsError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail=str(e)
        )
    except DataIntegrityError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="unable to process request"
        )
