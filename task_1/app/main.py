from fastapi import FastAPI

from app.routers import tasks

app = FastAPI()

app.include_router(tasks.router, tags=["Tasks"])

@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok"}