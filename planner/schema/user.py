from re import L
from pydantic import BaseModel, EmailStr, ConfigDict


class UserBase(BaseModel):
    email: EmailStr
    password: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "new@rmaol.com",
                "password": "strongPassword123!"
            }
        }
    )



class UserCreate(UserBase):
    pass


class UserRead(BaseModel):
    email: EmailStr
    
    model_config = ConfigDict(from_attributes=True)


class UserSignin(BaseModel):
    email: EmailStr
    password: str

