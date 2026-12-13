import uuid

from tests.integration.test_module12_routes import client


def create_account(client):
    name = "test_" + uuid.uuid4().hex[:10]
    response = client.post("/users/register", json={
        "username": name,
        "email": name + "@example.com",
        "password": "SecurePass123!",
    })
    assert response.status_code == 201
    login = client.post("/users/login", json={
        "username": name, "password": "SecurePass123!",
    })
    assert login.status_code == 200
    return {"Authorization": "Bearer " + login.json()["access_token"]}


def test_calculation_ownership_and_bread(client):
    first = create_account(client)
    second = create_account(client)
    data = {"a": 12, "b": 3, "type": "Divide"}

    created = client.post("/calculations", json=data, headers=first)
    assert created.status_code == 201
    calculation_id = created.json()["id"]
    assert created.json()["result"] == 4

    assert client.get("/calculations", headers=second).json() == []
    assert client.get(f"/calculations/{calculation_id}", headers=second).status_code == 404
    assert client.put(f"/calculations/{calculation_id}", json=data, headers=second).status_code == 404
    assert client.delete(f"/calculations/{calculation_id}", headers=second).status_code == 404

    assert client.get(f"/calculations/{calculation_id}", headers=first).json()["result"] == 4
    updated = client.put(f"/calculations/{calculation_id}", headers=first, json={
        "a": 7, "b": 5, "type": "Add",
    })
    assert updated.status_code == 200
    assert updated.json()["result"] == 12
    assert client.get(f"/calculations/{calculation_id}", headers=first).json()["result"] == 12

    summary = client.get("/calculations/summary", headers=first)
    assert summary.status_code == 200
    assert summary.json()["operations"]["Add"] == 1

    assert client.delete(f"/calculations/{calculation_id}", headers=first).status_code == 204
    assert client.get(f"/calculations/{calculation_id}", headers=first).status_code == 404


def test_invalid_and_unauthorized_calculations(client):
    headers = create_account(client)
    assert client.get("/calculations", headers={"Authorization": ""}).status_code == 401
    assert client.get("/calculations/summary", headers={"Authorization": "Bearer bad.token"}).status_code == 401
    assert client.post("/calculations", headers=headers, json={
        "a": 10, "b": 0, "type": "Divide",
    }).status_code == 400
    assert client.post("/calculations", headers=headers, json={
        "a": 10, "b": 2, "type": "Square",
    }).status_code == 400
