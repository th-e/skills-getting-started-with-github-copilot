"""Shared pytest fixtures for the backend API tests."""

import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    """Provide a TestClient for exercising the FastAPI app."""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities():
    """Snapshot the in-memory activities DB and restore it after each test.

    The app stores activities in a module-level dict that signup/unregister
    mutate. Restoring a deep copy keeps tests independent of execution order.
    """
    snapshot = copy.deepcopy(activities)
    yield
    activities.clear()
    activities.update(snapshot)
