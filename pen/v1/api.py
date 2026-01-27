from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from pen.database import yield_db
from pen.models import Pen


api_router = APIRouter()

@api_router.get("/info", response_model=dict)
def get_status():
    return {
        "version": "1.0.0",
        "status": "PEN v1 API is running"
    }



@api_router.get("/list", response_model=list)
async def list_pens(db: Session = Depends(yield_db)):
    stmt = select(Pen).where(Pen.is_active == True)
    pens = db.scalars(stmt).all()
    return pens
