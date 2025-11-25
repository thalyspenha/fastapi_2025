import pytest
from fastapi.testclient import TestClient

from fastapi_2025.app import app


@pytest.fixture
def client():
    return TestClient(app)
