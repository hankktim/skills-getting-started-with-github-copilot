import pytest
from fastapi.testclient import TestClient

from src import app as api


@pytest.fixture
def activities(monkeypatch):
    test_activities = {
        "Chess Club": {
            "description": "Learn strategies and compete in chess tournaments",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["student@example.com"],
        },
        "Art Club": {
            "description": "Explore drawing and painting",
            "schedule": "Mondays, 3:30 PM - 5:00 PM",
            "max_participants": 18,
            "participants": [],
        },
    }
    monkeypatch.setattr(api, "activities", test_activities)
    return test_activities


@pytest.fixture
def client(activities):
    with TestClient(api.app, follow_redirects=False) as test_client:
        yield test_client
