
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Task Tracker API is running"
    }

def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_filter_tasks():
    response = client.get("/tasks/filter")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Task filter feature"
    }
