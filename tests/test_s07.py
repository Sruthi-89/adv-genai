"""Session 7 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s07.py -k step2     only what you built in step 2
    uv run pytest tests/test_s07.py              everything: 8 passed

The tests read YOUR file: mywork/async_branch.py
They start their own (slow) copy of the head office, so you do not need it running.
"""
import asyncio
import importlib.util
import sys
import time
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))

SLOW = 0.3          # every rate takes 0.3 seconds in the tests
FIVE = ["USD", "EUR", "GBP", "AED", "SGD"]
FIVE_RATES = [84.5, 91.2, 107.3, 23.0, 63.4]


@pytest.fixture(scope="module")
def hq():
    spec = importlib.util.spec_from_file_location("head_office", ROOT / "tools" / "head_office.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    server, base_url = module.start(slow=SLOW)
    server.base_url = base_url
    yield server
    server.shutdown()


@pytest.fixture(scope="module")
def ab():
    if not (MYWORK / "async_branch.py").exists():
        pytest.fail("mywork/async_branch.py not found. Create it in VS Code (step 1), "
                    "or catch up: copy catchup\\s07\\step1.py mywork\\async_branch.py")
    import async_branch
    return async_branch


def need(ab, name, step):
    """The function or class the test needs, or a plain message saying which step adds it."""
    if not hasattr(ab, name):
        pytest.fail(f"{name} is not in your file yet. It is added in step {step}. "
                    f"Check the spelling, or catch up: copy catchup\\s07\\step{step}.py mywork\\async_branch.py")
    return getattr(ab, name)


def run(coro_fn, *args):
    """Run one of your async functions and time it."""
    start = time.perf_counter()
    result = asyncio.run(coro_fn(*args))
    return result, time.perf_counter() - start


# ---- Step 1 · a Pydantic model -----------------------------------------------
def test_step1_amount_text_becomes_a_number(ab):
    Application = need(ab, "Application", 1)
    app = Application(name="Ravi", amount="20000")
    assert app.amount == 20000 and isinstance(app.amount, int), (
        f"amount came back as {app.amount!r}. Declare it as  amount: int  so Pydantic turns \"20000\" into 20000.")
    assert app.name == "Ravi"


def test_step1_bad_rows_are_refused(ab):
    Application = need(ab, "Application", 1)
    for bad, why in [({"name": "Meera", "amount": 0}, "amount 0 is not more than 0 (Field(gt=0))"),
                     ({"name": "", "amount": 5000}, "an empty name has no characters (Field(min_length=1))"),
                     ({"name": "Zoya", "amount": "lots"}, "\"lots\" is not a number")]:
        try:
            Application(**bad)
        except ValidationError:
            continue
        pytest.fail(f"Application({bad}) was accepted, but {why}. It should raise ValidationError.")


# ---- Step 2 · check() ------------------------------------------------------
def test_step2_check_lets_a_good_row_through(ab):
    check = need(ab, "check", 2)
    app = check({"name": "Ravi", "amount": "20000"})
    assert app is not None, "check() returned None for a good row. It should return the Application."
    assert app.amount == 20000


def test_step2_check_refuses_a_bad_row_without_crashing(ab, capsys):
    check = need(ab, "check", 2)
    result = check({"name": "Meera", "amount": 0})
    assert result is None, f"check() returned {result!r} for amount 0. It should print why and return None."
    assert "refused" in capsys.readouterr().out, "check() should print  refused: <the reason>"


# ---- Step 3 · async, one by one ----------------------------------------------
def test_step3_rates_in_turn(ab, hq):
    rates_in_turn = need(ab, "rates_in_turn", 3)
    need(ab, "get_rate", 3)
    rates, took = run(rates_in_turn, hq.base_url, "demo-key", FIVE)
    assert list(rates) == FIVE_RATES, f"got {rates}, expected {FIVE_RATES} (same order as the currencies)"
    assert took >= 5 * SLOW * 0.9, "one by one should wait for each answer in turn"


# ---- Step 4 · async, all together ---------------------------------------------
def test_step4_rates_together_same_answers_much_faster(ab, hq):
    rates_together = need(ab, "rates_together", 4)
    rates, took = run(rates_together, hq.base_url, "demo-key", FIVE)
    assert list(rates) == FIVE_RATES, f"got {rates}, expected {FIVE_RATES} (gather keeps the order)"
    assert took < 5 * SLOW * 0.6, (
        f"took {took:.1f} s for 5 rates. Together should take about one rate's time ({SLOW} s). "
        "Did you build the jobs list and use  await asyncio.gather(*jobs) ?")


def test_step4_unknown_currency_is_refused(ab, hq):
    rates_together = need(ab, "rates_together", 4)
    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(rates_together(hq.base_url, "demo-key", ["USD", "XYZ"]))


# ---- Step 5 · check, then send together --------------------------------------
def test_step5_send_all_sends_only_good_rows(ab, hq):
    send_all = need(ab, "send_all", 5)
    need(ab, "send", 5)
    before = hq.next_id
    rows = [{"name": "Ravi", "amount": "20000"},
            {"name": "Meera", "amount": 0},
            {"name": "Zoya", "amount": 15000}]
    ids, _ = run(send_all, hq.base_url, "demo-key", rows)
    ids = list(ids)
    assert len(ids) == 2, f"got {ids}. Meera (amount 0) should be refused by check(), so 2 ids come back."
    assert all(str(i).startswith("APP-") for i in ids), f"ids should look like APP-1001, got {ids}"
    assert hq.next_id == before + 2, "the head office should receive exactly 2 applications"
