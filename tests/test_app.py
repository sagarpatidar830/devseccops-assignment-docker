import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402


def get_client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home():
    response = get_client().get("/")
    assert response.status_code == 200
    assert response.data.decode() == "Hello from DevOps!"


def test_health():
    response = get_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_version():
    response = get_client().get("/version")
    assert response.status_code == 200
    assert "version" in response.get_json()
