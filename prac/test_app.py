from fastapi.testclient import TestClient
from prac.app_ import app
import pytest



client = TestClient(app)

def test_zero():
    response = client.get("/number", params={"number": 0})
    assert response.status_code == 200
    assert response.json() == {"number": 0}

def test_minus_five():
    response = client.get("/number", params={"number": -5})
    assert response.status_code == 200
    assert response.json() == {"number": -5}

def test_NAN():
    response = client.get("/number", params={"number": 'text'})
    assert response.status_code == 422

def test_square():
    response = client.get("/square/3")
    assert response.status_code == 200
    assert response.json() == {"square": 9}


def test_model_valid():
    data = {"a": 5, "b": 10}
    response = client.post("/model", json=data)
    assert response.status_code == 201
    assert response.json() == data

def test_model_invalid():
    response = client.post("/model", json={"tt": 5, "b": 10, "c": 15})
    assert response.status_code == 422