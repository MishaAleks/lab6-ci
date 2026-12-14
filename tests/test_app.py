import pytest

from src.app import app


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_add(client):
    resp = client.get("/calc/add?a=2&b=3")
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 5


def test_div_zero(client):
    assert client.get("/calc/div?a=1&b=0").status_code == 400


def test_bad_params(client):
    assert client.get("/calc/add?a=x&b=1").status_code == 400


def test_unknown_op(client):
    assert client.get("/calc/pow?a=1&b=2").status_code == 404
