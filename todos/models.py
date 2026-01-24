from os import setegid
from pydantic import BaseModel

class TodoItem(BaseModel):
    item: str
    status: str

class TodoBase(BaseModel):
    item: str

class Todo(TodoBase):
    id: int
    item: TodoItem

    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "item": "Example schema!"
          }
        }


class TodoList(BaseModel):
    todos: list[TodoBase]

