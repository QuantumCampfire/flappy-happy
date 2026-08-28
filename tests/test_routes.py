import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    with app.test_client() as test_client:
        yield test_client


def test_index_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Flappy Happy" in response.data


def test_index_wires_up_static_assets(client):
    response = client.get("/")
    body = response.data.decode("utf-8")
    assert "css/style.css" in body
    assert "js/game.js" in body


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
