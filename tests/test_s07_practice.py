"""Session 7 practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s07_practice.py          all: 6 passed
    uv run pytest tests/test_s07_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s07_practice.py
First:  copy starters\s07_practice.py mywork\s07_practice.py
They start their own head office, so you do not need it running.
"""
import asyncio
import importlib.util
from pathlib import Path

import pytest
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def p():
    mine = ROOT / "mywork" / "s07_practice.py"
    if not mine.exists():
        pytest.fail("mywork/s07_practice.py not found. Copy it first: "
                    "copy starters\\s07_practice.py mywork\\s07_practice.py")
    return load("s07_practice", mine)


@pytest.fixture(scope="module")
def hq():
    server, base_url = load("head_office", ROOT / "tools" / "head_office.py").start(slow=0.3)
    server.base_url = base_url
    yield server
    server.shutdown()


def test_easy_good_customer(p):
    c = p.Customer(name="Ravi", credit_score="720")
    assert getattr(c, "credit_score", None) == 720, "Customer needs  credit_score: int  (\"720\" becomes 720)"


def test_easy_bad_customers_are_refused(p):
    for bad in [{"name": "Meera", "credit_score": 100}, {"name": "Zoya", "credit_score": 950},
                {"name": "", "credit_score": 700}]:
        with pytest.raises(ValidationError):
            p.Customer(**bad)


def test_medium_counts(p):
    rows = [{"name": "Ravi", "credit_score": 720}, {"name": "Meera", "credit_score": 100},
            {"name": "Zoya", "credit_score": "700"}, {"name": "", "credit_score": 650}]
    assert p.count_valid(rows) == (2, 2), "Ravi and Zoya are good; Meera (100) and the empty name are bad"


def test_medium_empty_list(p):
    assert p.count_valid([]) == (0, 0)


def test_hard_all_eight_branches_in_order(p, hq):
    names = asyncio.run(p.branches_together(hq.base_url, "demo-key", [1, 2, 3]))
    assert names is not None and len(names) == 8, f"expected 8 branch names, got {names}"
    assert names[0] == "Ameerpet" and names[-1] == "Kondapur"


def test_hard_pages_are_fetched_together(p, hq):
    import time
    start = time.perf_counter()
    names = asyncio.run(p.branches_together(hq.base_url, "demo-key", [1, 2, 3]))
    took = time.perf_counter() - start
    assert names is not None and len(names) == 8, "write branches_together first (the test above)"
    assert took < 0.7, f"took {took:.1f} s: one page at a time takes 0.9 s. Fetch the 3 pages together with asyncio.gather"
