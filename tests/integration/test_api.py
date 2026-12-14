import os

import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


def test_health():
    resp = requests.get(f"{BASE_URL}/health", timeout=5)
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_mul_over_http():
    resp = requests.get(f"{BASE_URL}/calc/mul", params={"a": 6, "b": 7}, timeout=5)
    assert resp.status_code == 200
    assert resp.json()["result"] == 42


def test_div_zero_over_http():
    resp = requests.get(f"{BASE_URL}/calc/div", params={"a": 1, "b": 0}, timeout=5)
    assert resp.status_code == 400
