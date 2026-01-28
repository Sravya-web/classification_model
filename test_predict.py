"""Tests for FastAPI prediction endpoint."""

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture(name="client")
def fixture_client():
    """Create a TestClient instance."""
    return TestClient(app)


def test_prediction(client):
    """Test prediction endpoint returns valid response."""
    response = client.post(
        "/predict",
        json={
            "feature1": 1.0,
            "feature2": 2.0,
            "feature3": 3.0,
        },
    )

    assert response.status_code == 200
    assert "prediction" in response.json()

