from pydantic import BaseModel, EmailStr


class UserDetail(BaseModel):
    email: EmailStr

class NewUser(BaseModel):
    email: EmailStr
    password: str


    class Config:
        schema_extra = {
            "example": {
                "email": "fastapi@packt.com",
                "password": "strong!!!"
            }
        }


class UserSignIn(BaseModel):
    email: EmailStr
    password: str

    class Config:
        schema_extra = {
            "example": {
                "enail": "fastapi@learner.com",
                "password": "keeplearning!!!"
            }
        }

class EventDetail(BaseModel):
    id: int
    title: str
    image: str 
    description: str
    tags: list[str]
    location: str

