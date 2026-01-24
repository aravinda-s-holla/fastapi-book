from contextlib import asynccontextmanager
from fastapi import FastAPI

from planner.database.connection import engine, Base
from planner.routes.users import user_router
from planner.routes.events import event_router

import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)


app.include_router(user_router)
app.include_router(event_router, prefix="/events", tags=["events"])



if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)



