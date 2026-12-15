"""Automated API tests for Happiness 4 Family endpoints."""

from collections.abc import Generator
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.session import Base, get_db
from app.main import app
from app.services.home_service import HomeService


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    """Provides a FastAPI TestClient backed by an isolated in-memory database.

    Args:
        None.

    Yields:
        TestClient: Configured test HTTP client with overridden DB dependency.
    """
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )
    Base.metadata.create_all(bind=test_engine)

    with TestingSessionLocal() as seed_db:
        HomeService(seed_db).ensure_default_services()

    def override_get_db() -> Generator[Session, None, None]:
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def test_health_endpoint(client: TestClient) -> None:
    """Verifies the health check endpoint returns HTTP 200 and ok status.

    Args:
        client (TestClient): Test HTTP client fixture.

    Returns:
        None.
    """
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_home_summary_returns_seeded_services(client: TestClient) -> None:
    """Verifies landing page summary returns active services and user counts.

    Args:
        client (TestClient): Test HTTP client fixture.

    Returns:
        None.
    """
    response = client.get("/api/v1/home/summary?selected_count=1")
    assert response.status_code == 200
    data = response.json()
    assert data["brand_name"] == "Happiness 4 Family"
    assert data["selected_count"] == 1
    assert data["available_services_count"] == 3
    assert data["registered_families_count"] == 0


def test_register_user_success_and_duplicate_rejection(client: TestClient) -> None:
    """Verifies user registration succeeds and rejects duplicate email or ID.

    Args:
        client (TestClient): Test HTTP client fixture.

    Returns:
        None.
    """
    payload = {
        "full_name": "Айгуль Нурланова",
        "email": "Aigul@Example.com",
        "phone_number": "+7 701 555 12 34",
        "identification_number": "900512450123",
    }
    created = client.post("/api/v1/users/register", json=payload)
    assert created.status_code == 201
    user_data = created.json()
    assert user_data["email"] == "aigul@example.com"
    assert user_data["full_name"] == "Айгуль Нурланова"
    assert user_data["identification_number"] == "900512450123"

    # Duplicate email should return 409 Conflict.
    dup_email = client.post(
        "/api/v1/users/register",
        json={**payload, "identification_number": "900512450999"},
    )
    assert dup_email.status_code == 409

    # Duplicate ID should return 409 Conflict.
    dup_id = client.post(
        "/api/v1/users/register",
        json={**payload, "email": "other@example.com"},
    )
    assert dup_id.status_code == 409


def test_register_user_invalid_payload(client: TestClient) -> None:
    """Verifies invalid email or short ID triggers HTTP 422 validation error.

    Args:
        client (TestClient): Test HTTP client fixture.

    Returns:
        None.
    """
    response = client.post(
        "/api/v1/users/register",
        json={
            "full_name": "А",
            "email": "not-an-email",
            "phone_number": "123",
            "identification_number": "12",
        },
    )
    assert response.status_code == 422
