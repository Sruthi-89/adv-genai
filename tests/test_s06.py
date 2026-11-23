"""Session 6 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s06.py -k step2     only what you built in step 2
    uv run pytest tests/test_s06.py              everything: 8 passed

The tests read YOUR file: mywork/head_office_client.py
They start their own copy of the head office, so you do not need it running.
"""
import importlib.util
import json
import sys
from pathlib import Path

import httpx
import pytest

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def hq():
    spec = importlib.util.spec_from_file_location("head_office", ROOT / "tools" / "head_office.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    server, base_url = module.start(retry_after=1)
    server.base_url = base_url
    yield server
    server.shutdown()


@pytest.fixture(scope="module")
def cl():
    if not (MYWORK / "head_office_client.py").exists():
        pytest.fail("mywork/head_office_client.py not found. Create it in VS Code (step 1), "
                    "or catch up: copy catchup\\s06\\step1.py mywork\\head_office_client.py")
    import head_office_client
    return head_office_client


def need(cl, name, step):
    """The function or class the test needs, or a plain message saying which step adds it."""
    if not hasattr(cl, name):
        pytest.fail(f"{name} is not in your file yet. It is added in step {step}. "
                    f"Check the spelling, or catch up: copy catchup\\s06\\step{step}.py mywork\\head_office_client.py")
    return getattr(cl, name)


def must_raise(fn, slip, why):
    try:
        fn()
    except slip:
        return
    except Exception as e:
        pytest.fail(f"{why}, so this should raise {slip.__name__}. It raised {type(e).__name__} instead: {e}")
    pytest.fail(f"{why}, so this should raise {slip.__name__}. Nothing was raised.")


# ---- Step 1 · JSON ---------------------------------------------------------

def test_step1_parse_rate(cl):
    parse_rate = need(cl, "parse_rate", 1)
    got = parse_rate('{"from": "USD", "to": "INR", "rate": 84.5}')
    assert got is not None, "parse_rate returned None. Did you forget the word return?"
    assert got == pytest.approx(84.5), f"parse_rate should give back just the number 84.5, but gave {got!r}"


# ---- Step 2 · GET ----------------------------------------------------------

def test_step2_get_rate(cl, hq):
    get_rate = need(cl, "get_rate", 2)
    got = get_rate(hq.base_url, "demo-key", "USD", "INR")
    assert got is not None, "get_rate returned None. Is the return line there?"
    assert got == pytest.approx(84.5), f"1 USD is 84.5 INR at the head office, but get_rate gave {got!r}"


def test_step2_unknown_currency_is_refused(cl, hq):
    get_rate = need(cl, "get_rate", 2)
    must_raise(lambda: get_rate(hq.base_url, "demo-key", "XYZ", "INR"), httpx.HTTPStatusError,
               "There is no rate for XYZ (404), and raise_for_status() turns a 404 into an error")


# ---- Step 3 · our own exception for 401 ------------------------------------

def test_step3_wrong_key_raises_auth_error(cl, hq):
    get_rate = need(cl, "get_rate", 2)
    auth_error = need(cl, "AuthError", 3)
    must_raise(lambda: get_rate(hq.base_url, "wrong-key", "USD", "INR"), auth_error,
               "With a wrong key the head office answers 401")


# ---- Step 4 · POST ---------------------------------------------------------

def test_step4_application_gets_an_id(cl, hq):
    submit = need(cl, "submit_application", 4)
    got = submit(hq.base_url, "demo-key", "Ravi", 1690000)
    assert got is not None, "submit_application returned None. Is the return line there?"
    assert isinstance(got, str) and got.startswith("APP-"), \
        f"The head office answers with an id like APP-1001, but submit_application gave {got!r}"


def test_step4_bad_application_is_refused(cl, hq):
    submit = need(cl, "submit_application", 4)
    must_raise(lambda: submit(hq.base_url, "demo-key", "Ravi", -5), httpx.HTTPStatusError,
               "An amount of -5 gets 400 from the head office, and raise_for_status() turns it into an error")


# ---- Step 5 · retry on 429 -------------------------------------------------

def test_step5_waits_and_tries_again(cl, hq):
    retry = need(cl, "get_with_retry", 5)
    hq.busy_calls, hq.busy_times = 0, []
    got = retry(f"{hq.base_url}/busy", "demo-key")
    assert got is not None, "get_with_retry returned None. Return response.json() when it works."
    assert got == {"status": "ok", "message": "head office is free now"}
    assert hq.busy_calls == 3, f"The head office is busy twice, then free: 3 calls, but you made {hq.busy_calls}"
    gaps = [b - a for a, b in zip(hq.busy_times, hq.busy_times[1:])]
    assert all(g >= 0.9 for g in gaps), \
        "Retry-After said wait 1 second, but you tried again straight away. Use time.sleep."


def test_step5_gives_up_after_its_tries(cl, hq):
    retry = need(cl, "get_with_retry", 5)
    too_busy = need(cl, "TooBusyError", 5)
    hq.busy_calls, hq.busy_times = 0, []
    must_raise(lambda: retry(f"{hq.base_url}/busy", "demo-key", tries=2), too_busy,
               "With only 2 tries the head office is busy both times")
    assert hq.busy_calls == 2, f"tries=2 means 2 calls, but you made {hq.busy_calls}"
