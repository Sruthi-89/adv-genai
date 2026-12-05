"""Session 4 practice. Run from the adv-genai folder, one level at a time:

    uv run pytest tests/test_s04_practice.py -k easy

The tests read YOUR file: mywork/s04_practice.py
"""
import sys
from pathlib import Path

import pytest

MYWORK = Path(__file__).resolve().parent.parent / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def pr():
    if not (MYWORK / "s04_practice.py").exists():
        pytest.fail("mywork/s04_practice.py not found. Copy starters/s04_practice.py "
                    "to mywork/s04_practice.py first.")
    import s04_practice
    return s04_practice


def test_easy_monthly_interest(pr):
    assert pr.monthly_interest(100000) == pytest.approx(1000.0), "the default rate is 12.0"
    assert pr.monthly_interest(100000, 9.0) == pytest.approx(750.0)
    assert pr.monthly_interest(100000, annual_rate=6.0) == pytest.approx(500.0)


def test_medium_parse_amount_converts(pr):
    assert pr.parse_amount("25,000") == pytest.approx(25000.0)
    assert pr.parse_amount("1,25,000.50") == pytest.approx(125000.5)
    assert pr.parse_amount("0") == 0


def test_medium_parse_amount_refuses_bad_text(pr):
    for bad in ["abc", "", "-500"]:
        with pytest.raises(pr.InvalidAmountError):
            pr.parse_amount(bad)


def test_hard_apply(pr):
    assert pr.apply(1000, pr.Transaction("deposit", 500)) == 1500
    assert pr.apply(1000, pr.Transaction("withdraw", 1000)) == 0, "withdrawing the whole balance is allowed"
    with pytest.raises(pr.InsufficientFundsError):
        pr.apply(1000, pr.Transaction("withdraw", 1500))


def test_hard_process_skips_refused_transactions(pr):
    day = [pr.Transaction("deposit", 500), pr.Transaction("withdraw", 5000),
           pr.Transaction("withdraw", 700), pr.Transaction("withdraw", 900)]
    assert pr.process(1000, day) == (800, 2)
    assert pr.process(1000, []) == (1000, 0)
