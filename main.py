from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

Status = Literal["pending", "in progress", "completed"]


class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Status


tasks = []


def find_index(task_id: int):
    for i, task in enumerate(tasks):
        if task.task_id == task_id:
            return i
    raise HTTPException(status_code=404, detail="Task is not found")


# CREATE
@app.post("/tasks", status_code=201)
def create_task(task: Task):
    for t in tasks:
        if t.task_id == task.task_id:
            raise HTTPException(status_code=400, detail="Task ID already exists")
    tasks.append(task)
    return task


# READ all (optional filter by status)
@app.get("/tasks")
def get_tasks(status: Optional[Status] = None):
    if status:
        return [t for t in tasks if t.status == status]
    return tasks


# READ one
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return tasks[find_index(task_id)]


# UPDATE
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    i = find_index(task_id)
    if task.task_id != task_id:
        raise HTTPException(status_code=400, detail="Task ID cannot be changed")
    tasks[i] = task
    return task


# DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks.pop(find_index(task_id))
    return {"message": "Task deleted"}