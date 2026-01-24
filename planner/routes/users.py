from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from planner.models.users import User
from planner.database.connection import get_db
from planner.schema.user import UserRead, UserCreate, UserSignin
from planner.utils import hash_password, verify_password



user_router = APIRouter(prefix="/users", tags=["users"])

users = {}


@user_router.post("/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def signup_new_user(payload: UserCreate, db: Session = Depends(get_db)) -> dict:
    payload_dict = payload.model_dump()
    payload_dict["hashed_password"] = hash_password(payload_dict.pop("password"))
    user = User(**payload_dict)
    db.add(user)
    db.commit()
    return user


@user_router.post("/signin", response_model=UserRead, status_code=status.HTTP_200_OK)
async def signin_user(payload: UserSignin, db: Session = Depends(get_db)) -> dict:
    stmt = select(User).where(User.email == payload.email)
    stored_user = db.scalars(stmt).first()

    if not stored_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": "Wrong credentials", "code": "CODE3"}
        )

    if verify_password(payload.password, stored_user.hashed_password) is False:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": "Wrong credentials", "code": "CODE2"}
        )

    return stored_user
