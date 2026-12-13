from tests.integration.test_module12_routes import client


def test_power_create_update_and_summary(client):
    created = client.post("/calculations", json={
        "a": 2, "b": 4, "type": "Power",
    })
    assert created.status_code == 201
    calculation_id = created.json()["id"]
    assert created.json()["result"] == 16

    saved = client.get(f"/calculations/{calculation_id}")
    assert saved.status_code == 200
    assert saved.json()["type"] == "Power"
    assert saved.json()["result"] == 16

    summary = client.get("/calculations/summary")
    assert summary.status_code == 200
    assert summary.json()["operations"]["Power"] == 1

    updated = client.put(f"/calculations/{calculation_id}", json={
        "a": 3, "b": 3, "type": "Power",
    })
    assert updated.status_code == 200
    assert updated.json()["result"] == 27

    assert client.get(f"/calculations/{calculation_id}").json()["result"] == 27
    assert client.delete(f"/calculations/{calculation_id}").status_code == 204
    assert client.get(f"/calculations/{calculation_id}").status_code == 404


def test_invalid_power_does_not_save(client):
    before = client.get("/calculations").json()

    for a, b in [(0, -1), (-4, 0.5), (1e308, 2)]:
        response = client.post("/calculations", json={
            "a": a, "b": b, "type": "Power",
        })
        assert response.status_code == 400

    assert client.get("/calculations").json() == before
