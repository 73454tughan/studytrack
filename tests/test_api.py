import os
import sys
import pytest

# Allow importing app.py and database.py from the project root
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import database
from app import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Create a Flask test client using a temporary SQLite database."""
    test_db = str(tmp_path / "test_tasks.db")
    monkeypatch.setattr(database, "DB_PATH", test_db)
    database.init_db()

    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_check(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_create_and_get_task(client):
    # Create a task
    res = client.post(
        "/api/tasks",
        json={
            "title": "Prepare presentation",
            "description": "Complete chapter 3 exercises",
            "priority": "high",
            "due_date": "2027-01-02",
        },
    )
    assert res.status_code == 201
    created = res.get_json()
    assert created["title"] == "Prepare presentation"
    assert created["completed"] is False

    # Fetch all tasks
    list_res = client.get("/api/tasks")
    assert list_res.status_code == 200
    assert len(list_res.get_json()) == 1

    # Fetch single task by ID
    single_res = client.get(f"/api/tasks/{created['id']}")
    assert single_res.status_code == 200
    assert single_res.get_json()["id"] == created["id"]


def test_update_and_delete_task(client):
    # Create
    created = client.post("/api/tasks", json={"title": "Write README"}).get_json()
    task_id = created["id"]

    # Update (mark completed)
    update_res = client.put(f"/api/tasks/{task_id}", json={"completed": True})
    assert update_res.status_code == 200
    assert update_res.get_json()["completed"] is True

    # Check stats
    stats = client.get("/api/stats").get_json()
    assert stats == {"total": 1, "done": 1, "pending": 0}

    # Delete
    del_res = client.delete(f"/api/tasks/{task_id}")
    assert del_res.status_code == 200

    # Confirm it is gone
    missing_res = client.get(f"/api/tasks/{task_id}")
    assert missing_res.status_code == 404


def test_validation_empty_title(client):
    res = client.post("/api/tasks", json={"title": "   "})
    assert res.status_code == 400
    assert "error" in res.get_json()
