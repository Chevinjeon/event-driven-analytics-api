def test_item_crud_and_search(client):
    r = client.post("/api/items/", json={"name": "Alpha", "description": "A"})
    assert r.status_code == 201
    a_id = r.json()["id"]
    r = client.post("/api/items/", json={"name": "Beta", "description": "B"})
    b_id = r.json()["id"]
    r = client.post("/api/items/", json={"name": "Alpine", "description": "C"})
    _ = r.json()["id"]

    g = client.get(f"/api/items/{a_id}")
    assert g.status_code == 200
    assert g.json()["name"] == "Alpha"

    s = client.get("/api/items/?q=Al")
    assert s.status_code == 200
    page = s.json()
    names = [it["name"] for it in page["items"]]
    assert "Alpha" in names and "Alpine" in names and "Beta" not in names

    u = client.put(f"/api/items/{b_id}", json={"name": "Beta-2"})
    assert u.status_code == 200
    assert u.json()["name"] == "Beta-2"

    d = client.delete(f"/api/items/{a_id}")
    assert d.status_code == 204
    g2 = client.get(f"/api/items/{a_id}")
    assert g2.status_code == 404