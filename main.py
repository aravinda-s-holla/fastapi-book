from contextlib import asynccontextmanager
from fastapi import FastAPI

from pen.v1.router import router as pen_v1_router
from pen.lifespan import startup as pen_startup
from planner.database.connection import engine, Base
from planner.routes.users import user_router
from planner.routes.events import event_router

# PEN

# eventhub
from eventhub.api.router import api_router as eventhub_router


import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    await pen_startup()
    yield

app = FastAPI(lifespan=lifespan)


# app.include_router(user_router)
# app.include_router(event_router, prefix="/events", tags=["events"])
# app.include_router(pen_v1_router)
app.include_router(eventhub_router, prefix="/eventhub", tags=["eventhub"])



if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)



