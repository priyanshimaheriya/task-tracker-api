
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

# In-memory list
tasks = []

# Pydantic Model
class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

# Model for updating status
class StatusUpdate(BaseModel):
    status: Literal["pending", "in_progress", "completed"]


# A) POST - Add a task
@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task added successfully", "task": task}


# A) GET - List all tasks
# B) Optional status filter
@app.get("/tasks")
def get_tasks(status: str = None):

    if status is not None:
        if status not in ["pending", "in_progress", "completed"]:
            raise HTTPException(
                status_code=400,
                detail="Invalid status"
            )

        return [task for task in tasks if task.status == status]

    return tasks


# A) GET - Fetch task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task.task_id == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


# B) PATCH - Update only task status
@app.patch("/tasks/{task_id}/status")
def update_status(task_id: int, update: StatusUpdate):

    for task in tasks:
        if task.task_id == task_id:
            task.status = update.status
            return {
                "message": "Status updated successfully",
                "task": task
            }

    raise HTTPException(status_code=404, detail="Task not found")
