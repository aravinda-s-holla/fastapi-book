from fastapi import APIRouter, Path, Query, HTTPException, status

from .models import Todo, TodoItem, TodoList

todo_router = APIRouter(prefix='/todos', tags=["test", "todos"])

todo_list = []

@todo_router.get("/")
async def say_hello() -> dict:
    return {"todos": todo_list}

@todo_router.get("/all", response_model=TodoList)
async def get_all_todos() -> dict:
    return {"todos": todo_list}


@todo_router.post("/")
async def add_todo(todo: Todo) -> dict:
    todo_list.append(todo)
    return {"message": "Todo added successfully", "status": 201}

@todo_router.get("/{todo_id}")
async def get_todo(todo_id: int = Path(..., 
title="The ID of the todo retrieve.", ge=1),
query: str = Query(None)) -> dict:

    resp = None
    for todo in todo_list:
        if todo.id == todo_id:
            resp = {"todo": todo}

    if resp and query:
        resp["q"] = query

    
    if resp:
        return resp 
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Not found'
        )


@todo_router.put("/{todo_id}")
async def update_todo(todo_item: TodoItem, todo_id: int = Path(..., title="The ID of the todo to be updated")) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_item
            return {"message": "todo updated successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="todo with supplied ID does not existsss"
    )


@todo_router.delete("/{todo_id}", status_code=status.HTTP_201_CREATED)
async def delete_todo(todo_id: int = Path(..., title="The ID of the todo to be deleted")) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo_list.remove(todo)
            return {"message": "todo deleted successfully"}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Not found any todo matching the supplied ID"
    )


@todo_router.delete("/")
def delete_all() -> dict:
    todo_list.clear()
    return {"message": "all todos deleted successfully"}


