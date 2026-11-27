"""Session 8 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s08.py -k step2     only what you built in step 2
    uv run pytest tests/test_s08.py              everything: 9 passed

The tests read YOUR file: mywork/branch_api.py
They call your API directly and start their own head office, so nothing needs to be running.
"""
import importlib.util
import sys
import warnings
from pathlib import Path

import pytest

with warnings.catch_warnings():          # the test client prints a harmless notice about its HTTP library
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def api():
    if not (MYWORK / "branch_api.py").exists():
        pytest.fail("mywork/branch_api.py not found. Create it in VS Code (step 1), "
                    "or catch up: copy catchup\\s08\\step1.py mywork\\branch_api.py")
    import branch_api
    if not hasattr(branch_api, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in your file. It is added in step 1.")
    return branch_api


@pytest.fixture(scope="module")
def client(api):
    return TestClient(api.app)


@pytest.fixture(scope="module")
def hq():
    spec = importlib.util.spec_from_file_location("head_office", ROOT / "tools" / "head_office.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    server, base_url = module.start()
    server.base_url = base_url
    yield server
    server.shutdown()


def need(client, method, path, step, **kwargs):
    """Call the endpoint. If it does not exist yet, say which step adds it."""
    response = getattr(client, method)(path, **kwargs)
    route = path.split("?")[0]
    if response.status_code in (404, 405) and "detail" in response.json() and response.json()["detail"] in ("Not Found", "Method Not Allowed"):
        pytest.fail(f"{method.upper()} {route} is not in your API yet. It is added in step {step}. "
                    f"Check the spelling of the path, or catch up: copy catchup\\s08\\step{step}.py mywork\\branch_api.py")
    return response


# ---- Step 1 · the app and /health ---------------------------------------------
def test_step1_health(client):
    r = need(client, "get", "/health", 1)
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}, f"/health returned {r.json()}; expected {{'status': 'ok'}}"


# ---- Step 2 · a path parameter and your own 404 -------------------------------
def test_step2_known_currency(client):
    r = need(client, "get", "/rates/USD", 2)
    assert r.status_code == 200
    assert r.json() == {"currency": "USD", "rate": 84.5}, f"got {r.json()}"


def test_step2_unknown_currency_is_404(client):
    need(client, "get", "/rates/USD", 2)
    r = client.get("/rates/XYZ")
    assert r.status_code == 404, f"/rates/XYZ answered {r.status_code}; raise HTTPException(status_code=404, ...)"
    assert "XYZ" in r.json()["detail"], "the detail should say which currency was not found"


# ---- Step 3 · a request body checked by Pydantic ------------------------------
def test_step3_good_application_is_created(client):
    r = need(client, "post", "/applications", 3, json={"name": "Ravi", "amount": "20000"})
    assert r.status_code == 201, f"a created application should answer 201, got {r.status_code} (status_code=201 in the decorator)"
    body = r.json()
    assert body["name"] == "Ravi" and body["amount"] == 20000, f"got {body}"
    assert str(body["id"]).startswith("BR-"), f"the id should look like BR-1, got {body['id']!r}"


def test_step3_bad_application_is_422(client):
    need(client, "post", "/applications", 3, json={"name": "Ravi", "amount": 20000})
    for bad in [{"name": "Meera", "amount": 0}, {"name": "", "amount": 5000}, {"name": "Zoya"}]:
        r = client.post("/applications", json=bad)
        assert r.status_code == 422, (f"{bad} answered {r.status_code}; expected 422. "
                                      "Is the parameter typed as  application: Application  with the Field rules?")


# ---- Step 4 · an async endpoint that calls the head office --------------------
def test_step4_quote(client, api, hq, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", hq.base_url)
    r = need(client, "get", "/quote?amount=1000&currency=EUR", 4)
    assert r.status_code == 200, f"got {r.status_code}: {r.text}"
    assert r.json() == {"amount": 1000, "currency": "EUR", "rate": 91.2, "rupees": 91200}, f"got {r.json()}"


def test_step4_currency_defaults_to_usd(client, api, hq, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", hq.base_url)
    r = need(client, "get", "/quote?amount=200", 4)
    assert r.status_code == 200 and r.json()["currency"] == "USD" and r.json()["rupees"] == 16900, f"got {r.text}"
    assert client.get("/quote?amount=lots").status_code == 422, "amount: int  should refuse text with 422"


def test_step4_head_office_down_is_502(client, api, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", "http://127.0.0.1:9")   # nothing listens here
    r = need(client, "get", "/quote?amount=1000", 4)
    assert r.status_code == 502, f"with the head office down, /quote answered {r.status_code}; expected 502"


# ---- Step 5 · pass the head office's 404 on -----------------------------------
def test_step5_unknown_currency_is_404_not_500(client, api, hq, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", hq.base_url)
    need(client, "get", "/quote?amount=1000", 4)
    try:
        r = client.get("/quote?amount=1000&currency=XYZ")
    except Exception as err:
        pytest.fail(f"/quote crashed for an unknown currency ({type(err).__name__}). "
                    "It is fixed in step 5: check for 404 before raise_for_status().")
    assert r.status_code == 404, f"an unknown currency answered {r.status_code}; expected 404 (step 5)"
    assert "XYZ" in r.json()["detail"]
