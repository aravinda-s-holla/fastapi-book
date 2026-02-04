from typing import Annotated

from fastapi import Depends
from pydantic import BaseModel

from .services import LoginService


# LoginServiceDep = Annotated[LoginService, Depends()]

# class AuthController:
#     def __init__(self, login_service: LoginServiceDep):
#         self.login_service = login_service

#     async def execute(self, payload: BaseModel) -> BaseModel