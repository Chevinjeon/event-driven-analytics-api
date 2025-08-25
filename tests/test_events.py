def test_record_events_and_trending(client):
    a = client.post("/api/items/", json={"name": "Phone", "description": ""}).json()
    b = client.post("/api/items/", json={"name": "Case", "description": ""}).json()
    c = client.post("/api/items/", json={"name": "Charger", "description": ""}).json()

    h = {"Idempotency-Key": "dup1"}
    r1 = client.post("/api/events/", json={"item_id": a["id"], "type": "view"}, headers=h)
    assert r1.status_code == 201
    r1_dup = client.post("/api/events/", json={"item_id": a["id"], "type": "view"}, headers=h)
    assert r1_dup.status_code == 201

    client.post("/api/events/", json={"item_id": a["id"], "type": "purchase"})
    client.post("/api/events/", json={"item_id": b["id"], "type": "view"})
    client.post("/api/events/", json={"item_id": b["id"], "type": "view"})
    client.post("/api/events/", json={"item_id": c["id"], "type": "purchase"})

    t = client.get("/api/events/trending?since_hours=24&top_k=3")
    assert t.status_code == 200
    lst = t.json()
    assert [x["name"] for x in lst] == ["Phone", "Charger", "Case"]
    assert [x["score"] for x in lst] == [4, 3, 2]