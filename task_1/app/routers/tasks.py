from fastapi import APIRouter, HTTPException

from app.db import tasks, counter
from app.schemas.tasks import Task, TaskCreate, TaskUpdate

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    print(tasks)
    return {"tasks": list(tasks.values())}

@router.post("/tasks", response_model=Task, status_code=201)
def create_task(task_in: TaskCreate):
    new_task_data = task_in.model_dump()
    new_task_data["id"] = counter.get_next()
    new_task = Task(**new_task_data)
    tasks[new_task_data["id"]] = new_task

    return new_task

def find_task(id):
    db_task = tasks.get(id)

    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return db_task

@router.put("/tasks/{id}", response_model=Task)
def update_task(id: int, task_update: TaskUpdate):
    db_task = find_task(id)
    
    update_data = task_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_task, key, value)

    return db_task

@router.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[id]
    return None
