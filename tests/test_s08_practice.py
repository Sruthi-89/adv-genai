"""Session 8 practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s08_practice.py          all: 6 passed
    uv run pytest tests/test_s08_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s08_practice.py
First:  copy starters\\s08_practice.py mywork\\s08_practice.py
"""
import importlib.util
import warnings
from pathlib import Path

import pytest

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def client():
    mine = ROOT / "mywork" / "s08_practice.py"
    if not mine.exists():
        pytest.fail("mywork/s08_practice.py not found. Copy it first: "
                    "copy starters\\s08_practice.py mywork\\s08_practice.py")
    spec = importlib.util.spec_from_file_location("s08_practice", mine)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return TestClient(module.app)


def test_easy_about(client):
    r = client.get("/about")
    assert r.status_code == 200, "GET /about is not there yet"
    assert r.json() == {"bank": "Setu Bank", "customers": 3}, f"got {r.json()}"


def test_medium_known_customer(client):
    r = client.get("/customers/SB1002")
    assert r.status_code == 200, "GET /customers/{customer_id} is not there yet"
    assert r.json() == {"id": "SB1002", "name": "Priya Sharma", "branch": "Mumbai"}, f"got {r.json()}"


def test_medium_unknown_customer_is_404(client):
    r = client.get("/customers/SB9999")
    assert r.status_code == 404 and "SB9999" in str(r.json().get("detail", "")), \
        "an unknown id should answer 404 with the id in the detail"
    assert client.get("/customers/SB1001").status_code == 200


def test_hard_emi(client):
    r = client.post("/emi", json={"principal": 500000, "annual_rate": 9, "months": 60})
    assert r.status_code == 200, f"POST /emi answered {r.status_code}"
    assert r.json() == {"emi": 10379}, f"got {r.json()}; expected an EMI of 10379"


def test_hard_emi_text_number_is_converted(client):
    r = client.post("/emi", json={"principal": "100000", "annual_rate": 12, "months": 12})
    assert r.status_code == 200 and r.json() == {"emi": 8885}, f"got {r.status_code} {r.text}"


def test_hard_bad_body_is_422(client):
    assert client.post("/emi", json={"principal": 500000, "annual_rate": 9, "months": 60}).status_code == 200, "write POST /emi first"
    for bad in [{"principal": 500000, "annual_rate": 9, "months": 0}, {"principal": -5, "annual_rate": 9, "months": 12}, {"principal": 500000}]:
        assert client.post("/emi", json=bad).status_code == 422, f"{bad} should answer 422"
