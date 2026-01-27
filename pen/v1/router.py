from fastapi import APIRouter
from .api import api_router

router = APIRouter(prefix="/pens/v1")

router.include_router(api_router, tags=["PEN v1 API"])

