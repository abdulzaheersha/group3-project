from backend.app import app
import json

def test_hello():
    client = app.test_client()
    resp = client.get("/api/hello")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["message"] == "Hello from Backend"
