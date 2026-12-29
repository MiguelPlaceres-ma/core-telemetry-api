from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_ingest_telemetry_flow():
    payload = {
        "device_id": "INV-BIO-09",
        "kwh_consumed": 18.4,
        "temperature_c": 55.2,
        "voltage_v": 228.5,
    }
    post_resp = client.post("/api/v1/telemetry", json=payload)
    assert post_resp.status_code == 201
    assert post_resp.json()["status"] == "OPTIMAL"

    summary_resp = client.get("/api/v1/telemetry/summary")
    assert summary_resp.status_code == 200
    assert summary_resp.json()["total_readings"] >= 1