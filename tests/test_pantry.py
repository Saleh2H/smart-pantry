from fastapi.testclient import TestClient


def test_authenticated_user_can_create_pantry_item(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    response = client.post(
        "/pantry/items",
        headers=auth_headers,
        json={
            "name": "rice",
            "quantity": 1.5,
            "unit": "kg",
            "expiry_date": "2026-06-01",
        },
    )

    data = response.json()

    assert response.status_code == 201
    assert data["name"] == "rice"
    assert data["quantity"] == 1.5


def test_user_can_list_own_pantry_items(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    client.post(
        "/pantry/items",
        headers=auth_headers,
        json={"name": "egg", "quantity": 2, "unit": "piece"},
    )

    response = client.get("/pantry/items", headers=auth_headers)

    data = response.json()

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["name"] == "egg"


def test_user_cannot_access_pantry_without_token(client: TestClient) -> None:
    response = client.get("/pantry/items")

    assert response.status_code == 401


def test_user_can_update_own_pantry_item(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    create_response = client.post(
        "/pantry/items",
        headers=auth_headers,
        json={"name": "milk", "quantity": 1, "unit": "liter"},
    )
    item_id = create_response.json()["id"]

    response = client.patch(
        f"/pantry/items/{item_id}",
        headers=auth_headers,
        json={"quantity": 2},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["quantity"] == 2


def test_user_can_delete_own_pantry_item(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    create_response = client.post(
        "/pantry/items",
        headers=auth_headers,
        json={"name": "tomato", "quantity": 3, "unit": "piece"},
    )
    item_id = create_response.json()["id"]

    delete_response = client.delete(f"/pantry/items/{item_id}", headers=auth_headers)
    list_response = client.get("/pantry/items", headers=auth_headers)

    assert delete_response.status_code == 204
    assert list_response.json() == []
