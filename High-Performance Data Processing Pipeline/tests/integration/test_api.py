from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200


def test_process():

    response = client.post("/process", json=[1, 2, 3])

    assert response.status_code == 200