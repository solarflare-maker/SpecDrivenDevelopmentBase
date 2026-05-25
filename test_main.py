from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_summary_endpoint():
    response = client.get("/summary")
    
    # Check if the server successfully responds
    assert response.status_code == 200
    
    # Check if the data matches the spec
    data = response.json()
    assert data["total_reports"] == 120
    assert data["status"] == "all clear"