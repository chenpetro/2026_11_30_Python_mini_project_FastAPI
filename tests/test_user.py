import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def client_user(client: TestClient):
    return TestClient(client.app, base_url=client.base_url)


def test_health_check(client_user: TestClient):
    response = client_user.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "'/user' works"}

def test_users_empty(client_user: TestClient):
    response = client_user.get("/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_user(client_user: TestClient):
    data = {"name": "John", "age": 30}
    response = client_user.post("/", json=data)
    assert response.status_code == 200
    assert response.json() == data