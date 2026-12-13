from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_needs_python_313():
    import math

    # math.fma() only exists since Python 3.13 -> AttributeError on 3.12
    assert math.fma(2, 3, 4) == 10


def test_add():
    r = client.get("/add", params={"a": 2, "b": 3})
    assert r.json() == {"result": 5}


def test_subtract_1():
    r = client.get("/subtract", params={"a": 5, "b": 3})
    assert r.json() == {"result": 2}


def test_subtrac_2():
    r = client.get("/subtract", params={"a": 5, "b": 8})
    assert r.json() == {"result": -3}


def test_create_and_get_todo():
    r = client.post("/todos", json={"title": "learn CI"})
    assert r.status_code == 201
    todo_id = r.json()["id"]
    r = client.get(f"/todos/{todo_id}")
    assert r.json()["title"] == "learn CI"


def test_missing_todo():
    assert client.get("/todos/9999").status_code == 404
