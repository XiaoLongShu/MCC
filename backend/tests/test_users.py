def test_list_users_requires_authentication(client):
    response = client.get("/api/v1/users")

    assert response.status_code == 401


def test_list_users_returns_users(authenticated_client, test_user):
    response = authenticated_client.get("/api/v1/users")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == str(test_user.id)
    assert data["items"][0]["email"] == test_user.email


def test_list_users_pagination(authenticated_client, db_session):
    from app.models.user import User

    second_user = User(
        email="second@example.com",
        password_hash="test-hash",
        display_name="Second User",
    )

    db_session.add(second_user)
    db_session.commit()

    response = authenticated_client.get(
        "/api/v1/users?skip=0&limit=1"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 2
    assert len(data["items"]) == 1
    assert data["limit"] == 1


def test_list_users_does_not_expose_password_hash(
    authenticated_client,
):
    response = authenticated_client.get("/api/v1/users")

    assert response.status_code == 200

    user_data = response.json()["items"][0]

    assert "password_hash" not in user_data


def test_list_users_rejects_invalid_pagination(
    authenticated_client,
):
    response = authenticated_client.get(
        "/api/v1/users?skip=-1"
    )

    assert response.status_code == 422
