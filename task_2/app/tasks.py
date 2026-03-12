import csv, httpx
from app.celery_app import celery_app

@celery_app.task(name="fetch_users")
def fetch_users():
    response = httpx.get("https://jsonplaceholder.typicode.com/users")
    response.raise_for_status()
    users = response.json()
    save_users(users)
    return {"saved": len(users)}

def save_users(users) -> None:
    with open("users.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "email"])
        writer.writeheader()
        writer.writerows({"id": u["id"], "name": u["name"], "email": u["email"]} for u in users)
    
    return None
