import pytest
import app as student_app

@pytest.fixture()
def client(tmp_path, monkeypatch):
    database = tmp_path / "test_students.db"
    monkeypatch.setattr(student_app, "DATABASE", str(database))
    student_app.app.config["TESTING"] = True
    with student_app.app.test_client() as client:
        student_app.init_db()
        yield client

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Management System" in response.data

def test_add_student(client):
    response = client.post("/add", data={
        "name": "Ali Khan", "email": "ali@example.com", "course": "Software Engineering"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Ali Khan" in response.data

def test_update_student(client):
    client.post("/add", data={
        "name": "Ali Khan", "email": "ali@example.com", "course": "Software Engineering"
    })
    response = client.post("/update/1", data={
        "name": "Ali Ahmed", "email": "ali@example.com", "course": "DevOps"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data
    assert b"DevOps" in response.data

def test_delete_student(client):
    client.post("/add", data={
        "name": "Ali Khan", "email": "ali@example.com", "course": "Software Engineering"
    })
    response = client.post("/delete/1", follow_redirects=True)
    assert response.status_code == 200
    assert b"No students yet" in response.data

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}
