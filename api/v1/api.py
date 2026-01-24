from fastapi import FastAPI
from todos.todo import todo_router
# from planner.routes.users import user_router
# from planner.routes.events import event_router

app = FastAPI()

@app.get("/")
async def welcome() -> dict:
    return {"message": "Welcome to the API"}


app.include_router(todo_router)
# app.include_router(user_router)
# app.include_router(event_router)
