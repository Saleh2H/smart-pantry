from fastapi.testclient import TestClient


def test_register_user(client: TestClient) -> None:
    response = client.post(
        "/auth/register",
        json={
            "email": "saleh@example.com",
            "username": "saleh",
            "password": "strong-password",
        },
    )

    data = response.json()

    assert response.status_code == 201
    assert data["email"] == "saleh@example.com"
    assert data["username"] == "saleh"
    assert "hashed_password" not in data


def test_login_user(client: TestClient) -> None:
    client.post(
        "/auth/register",
        json={
            "email": "saleh@example.com",
            "username": "saleh",
            "password": "strong-password",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "saleh@example.com",
            "password": "strong-password",
        },
    )

    data = response.json()

    assert response.status_code == 200
    assert data["token_type"] == "bearer"
    assert data["access_token"]


def test_get_current_user_with_token(client: TestClient, auth_headers: dict[str, str]) -> None:
    response = client.get("/auth/me", headers=auth_headers)

    data = response.json()

    assert response.status_code == 200
    assert data["email"] == "user@example.com"
    assert data["username"] == "testuser"


def test_reject_invalid_login(client: TestClient) -> None:
    client.post(
        "/auth/register",
        json={
            "email": "saleh@example.com",
            "username": "saleh",
            "password": "strong-password",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "saleh@example.com",
            "password": "wrong-password",
        },
    )

    assert response.status_code == 401
