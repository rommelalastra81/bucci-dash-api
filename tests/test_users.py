import bcrypt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.base import Base
from app.database.session import get_db
from app.main import app
from app.models.user import User


@pytest.fixture
def test_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def client(test_engine):
    test_session = sessionmaker(bind=test_engine)

    def override_get_db():
        with test_session() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()


def test_create_user_hashes_password_and_does_not_return_it(
    client: TestClient, test_engine
) -> None:
    response = client.post(
        "/users/createuser",
        json={
            "firstname": "Ada",
            "lastname": "Lovelace",
            "email": "ada@example.com",
            "password": "secure password",
        },
    )

    assert response.status_code == 201
    assert set(response.json()) == {
        "id",
        "firstname",
        "lastname",
        "email",
        "date_created",
    }

    with Session(test_engine) as session:
        user = session.scalar(select(User).where(User.email == "ada@example.com"))
        assert user is not None
        assert bcrypt.checkpw(
            b"secure password", user.password.encode("ascii")
        )
        assert user.password != "secure password"


def test_create_user_rejects_duplicate_email(client: TestClient) -> None:
    user_data = {
        "firstname": "Ada",
        "lastname": "Lovelace",
        "email": "ada@example.com",
        "password": "secure password",
    }

    assert client.post("/users/createuser", json=user_data).status_code == 201
    response = client.post("/users/createuser", json=user_data)

    assert response.status_code == 409
    assert response.json()["detail"] == "A user with this email already exists."


def test_create_user_rejects_password_over_bcrypt_limit(client: TestClient) -> None:
    response = client.post(
        "/users/createuser",
        json={
            "firstname": "Ada",
            "lastname": "Lovelace",
            "email": "ada@example.com",
            "password": "a" * 73,
        },
    )

    assert response.status_code == 422
