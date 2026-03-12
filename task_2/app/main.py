from fastapi import FastAPI
from celery.result import AsyncResult

from app.tasks import fetch_users
from app.celery_app import celery_app
    
app = FastAPI()

@app.post("/fetch")
def run_task():
    task = fetch_users.delay()
    return {"task_id": task.id}

@app.get("/status/{task_id}")
def task_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {"status": result.status, "result": result.result}