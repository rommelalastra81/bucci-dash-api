from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_root() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_item_query() -> None:
    response = client.get("/items/42?q=search")

    assert response.status_code == 200
    assert response.json() == {"item_id": 42, "q": "search"}


def test_user_fallback() -> None:
    response = client.get("/users/99")

    assert response.status_code == 200
    assert response.json() == {"user_id": 99}
