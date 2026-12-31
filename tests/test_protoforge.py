from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["team"] == "Itachi_rs"


def test_generate_healthcare_prototype():
    r = client.post("/api/generate", json={"prompt": "Rural clinic patient vital triage app", "refinement": "Add alert badge"})
    assert r.status_code == 200
    body = r.json()
    assert "prototype_html" in body and "<html" in body["prototype_html"].lower()
    assert len(body["prd"]["mvp_features"]) >= 3
    assert len(body["api_endpoints"]) >= 3


def test_index_serves_ui():
    r = client.get("/")
    assert r.status_code == 200
    assert "ProtoForge AI" in r.text
