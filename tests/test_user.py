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
    created_user = response.json()
    assert created_user["name"] == data["name"]
    assert created_user["age"] == data["age"]
    assert isinstance(created_user["id"], int)


def test_get_user_by_id(client_user: TestClient):
    # First, create a user
    data = {"name": "Alice", "age": 25}
    create_response = client_user.post("/", json=data)
    assert create_response.status_code == 200
    created_user = create_response.json()
    user_id = created_user["id"]

    # Now, get the user by ID
    response = client_user.get(f"/{user_id}")
    assert response.status_code == 200
    assert response.json() == created_user

def test_get_user_by_id_not_found(client_user: TestClient):
    response = client_user.get("/999")  # Assuming 999 is a non-existent user ID
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_delete_user_by_id(client_user: TestClient):
    # First, create a user
    data = {"name": "Bob", "age": 40}
    create_response = client_user.post("/", json=data)
    assert create_response.status_code == 200
    created_user = create_response.json()
    user_id = created_user["id"]

    # Now, delete the user by ID
    delete_response = client_user.delete(f"/{user_id}")
    assert delete_response.status_code == 200
    assert delete_response.json() == {"message": "User deleted successfully"}

    # Verify that the user is no longer in the database
    get_response = client_user.get(f"/{user_id}")
    assert get_response.status_code == 404

def test_delete_user_by_id_not_found(client_user: TestClient):
    response = client_user.delete("/999")  # Assuming 999 is a non-existent user ID
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user_username_taken(client_user: TestClient):
    # First, create a user
    data = {"name": "Charlie", "age": 28}
    create_response = client_user.post("/", json=data)
    assert create_response.status_code == 200

    # Now, try to create another user with the same name
    response = client_user.post("/", json=data)
    assert response.status_code == 400
    assert response.json() == {"detail": "Username already taken"}

def test_update_by_id(client_user: TestClient):
    response = client_user.put("/1")  # Assuming 1 is a valid user ID
    assert response.status_code == 200
    assert response.json() == {"message": "Update by id 1 works!"}