import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.db import tasks, counter

@pytest.fixture(autouse=True)
def before_and_after():
    tasks.clear()
    counter.clear()
    yield

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_get_tasks():
    # Create
    client.post("/tasks", json={"title": "Task 1"})
    
    # Get tasks
    response = client.get("/tasks")
    assert response.status_code == 200
    assert "tasks" in response.json()
    assert len(response.json()["tasks"]) >= 1

def test_create_task():
    # Create
    response = client.post(
        "/tasks",
        json={"title": "TestTitle", "description": "TestDescription", "completed": False},
    )
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "TestTitle"
    assert data["description"] == "TestDescription"
    assert data["completed"] == False

def test_update_task():
    # Create
    create_res = client.post("/tasks", json={"title": "Old Title"})
    task_id = create_res.json()["id"]

    # Update
    update_res = client.put(f"/tasks/{task_id}", json={"completed": True})
    assert update_res.status_code == 200
    assert update_res.json()["completed"] == True
    assert update_res.json()["title"] == "Old Title"

def test_delete_task():
    # Create
    create_res = client.post("/tasks", json={"title": "To delete"})
    task_id = create_res.json()["id"]

    # Delete
    delete_res = client.delete(f"/tasks/{task_id}")
    assert delete_res.status_code == 204

    get_res = client.get(f"/tasks")
    assert len(get_res.json()["tasks"]) == 0