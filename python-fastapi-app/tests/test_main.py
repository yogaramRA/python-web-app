import pytest
from fastapi.testclient import TestClient
from main import app, token_storage

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_storage():
    """Clear token storage before each test"""
    token_storage.clear()
    yield
    token_storage.clear()

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "message": "Token Generator API is running"
    }

def test_generate_single_token():
    """Test generating a single token"""
    response = client.post(
        "/generate-token",
        json={"count": 1, "length": 32}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert len(data["tokens"]) == 1
    assert len(data["tokens"][0]) <= 32

def test_generate_multiple_tokens():
    """Test generating multiple tokens"""
    response = client.post(
        "/generate-token",
        json={"count": 5, "length": 16}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 5
    assert len(data["tokens"]) == 5
    for token in data["tokens"]:
        assert len(token) <= 16

def test_generate_token_validation():
    """Test validation for token generation"""
    # Test count too high
    response = client.post(
        "/generate-token",
        json={"count": 101, "length": 32}
    )
    assert response.status_code == 422
    
    # Test length too low
    response = client.post(
        "/generate-token",
        json={"count": 1, "length": 5}
    )
    assert response.status_code == 422

def test_get_all_tokens():
    """Test retrieving all tokens"""
    # Generate some tokens first
    client.post("/generate-token", json={"count": 3, "length": 16})
    
    response = client.get("/tokens")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 3
    assert len(data["tokens"]) == 3

def test_clear_tokens():
    """Test clearing all tokens"""
    # Generate some tokens first
    client.post("/generate-token", json={"count": 2, "length": 16})
    
    response = client.delete("/tokens")
    assert response.status_code == 200
    assert response.json()["remaining"] == 0
    
    # Verify tokens are cleared
    response = client.get("/tokens")
    data = response.json()
    assert data["count"] == 0

def test_get_token_by_id():
    """Test getting a specific token by ID"""
    # Generate tokens first
    client.post("/generate-token", json={"count": 3, "length": 16})
    
    response = client.get("/tokens/1")
    assert response.status_code == 200
    assert "token" in response.json()
    assert response.json()["index"] == 1

def test_get_token_by_invalid_id():
    """Test getting a token with invalid ID"""
    response = client.get("/tokens/999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()

def test_root_endpoint():
    """Test the root endpoint returns HTML"""
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
