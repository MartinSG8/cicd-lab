import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

APP_VERSION = os.getenv("APP_VERSION", "dev")

app = FastAPI(title="cicd-lab", version=APP_VERSION)

_todos: dict[int, str] = {}


class Todo(BaseModel):
    title: str


@app.get("/health")
def health() -> dict:
    raise HTTPException(status_code=500, detail="Service is unhealthy")
    # return {"status": "ok", "version": APP_VERSION}


@app.get("/add")
def add(a: int, b: int) -> dict:
    return {"result": a + b}


@app.get("/subtract")
def subtract(a: int, b: int) -> dict:
    return {"result": a - b}


@app.post("/todos", status_code=201)
def create_todo(todo: Todo) -> dict:
    todo_id = len(_todos) + 1
    _todos[todo_id] = todo.title
    return {"id": todo_id, "title": todo.title}


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int) -> dict:
    if todo_id not in _todos:
        raise HTTPException(status_code=404, detail="not found")
    return {"id": todo_id, "title": _todos[todo_id]}
