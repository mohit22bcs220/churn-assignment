from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_high_risk():
    response = client.post("/predict-risk", json={
        "customer_id": "1",
        "contract_type": "Month-to-Month",
        "monthly_charge_increase": True,
        "complaint_ticket": True,
        "tickets_last_7_days": 3,
        "tickets_last_30_days": 6
    })
    assert response.status_code == 200
    assert response.json()["risk"] == "HIGH"