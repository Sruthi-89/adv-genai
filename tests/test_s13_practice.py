"""Session 13 practice checks. Run from the adv-genai folder:
    uv run pytest tests/test_s13_practice.py          all: 6 passed
    uv run pytest tests/test_s13_practice.py -k easy  one level at a time
The tests read YOUR file: mywork/s13_practice.py   (they use a pretend LLM, not the real one)
First:  copy starters\\s13_practice.py mywork\\s13_practice.py
"""
import importlib.util
import os
import warnings
from pathlib import Path
from types import SimpleNamespace

import pytest

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("API_KEY", "not-a-real-key")
GOOD = '{"mood": "angry", "score": 1}'
BAD = '{"mood": "furious", "score": 1}'
TEXT = "The app logs me out every time I try to pay a bill."


@pytest.fixture(scope="module")
def mine():
    path = ROOT / "mywork" / "s13_practice.py"
    if not path.exists():
        pytest.fail("mywork/s13_practice.py not found. Copy it first: "
                    "copy starters\\s13_practice.py mywork\\s13_practice.py")
    spec = importlib.util.spec_from_file_location("s13_practice", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ask(mine, monkeypatch, answers):
    calls = []

    async def create(**kwargs):
        calls.append({**kwargs, "messages": [dict(m) for m in kwargs.get("messages", [])]})
        answer = answers[min(len(calls), len(answers)) - 1]
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer))])

    monkeypatch.setattr(mine, "client", SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create))))
    response = TestClient(mine.app, raise_server_exceptions=False).post("/mood", json={"text": TEXT})
    assert response.status_code != 404, "POST /mood is not there yet (medium)"
    return response, calls


def test_easy_the_model_accepts_a_good_answer(mine):
    m = mine.Mood(mood="happy", score=5)
    assert (m.mood, m.score) == ("happy", 5)


def test_easy_the_model_refuses_bad_answers(mine):
    from pydantic import ValidationError
    for bad in ({"mood": "furious", "score": 3}, {"mood": "happy", "score": 9}, {"mood": "happy"}):
        with pytest.raises(ValidationError):
            mine.Mood(**bad)


def test_medium_a_good_answer_comes_back_checked(mine, monkeypatch):
    response, calls = ask(mine, monkeypatch, [GOOD])
    assert response.status_code == 200, f"got {response.status_code}"
    assert response.json() == {"mood": "angry", "score": 1}, f"got {response.json()}"
    assert calls[0].get("response_format") == {"type": "json_object"}, "switch JSON mode on"
    assert "json" in calls[0]["messages"][0]["content"].lower(), "SYSTEM must ask for JSON"
    assert calls[0]["messages"][-1]["content"] == TEXT


def test_medium_an_answer_that_is_never_valid_gives_502(mine, monkeypatch):
    response, calls = ask(mine, monkeypatch, [BAD])
    assert response.status_code == 502, f"got {response.status_code}, expected 502"


def test_hard_one_bad_answer_is_repaired(mine, monkeypatch):
    response, calls = ask(mine, monkeypatch, [BAD, GOOD])
    assert response.status_code == 200, f"got {response.status_code}: the repair is not there yet"
    assert len(calls) == 2 and len(calls[1]["messages"]) == 4


def test_hard_never_more_than_two_calls(mine, monkeypatch):
    response, calls = ask(mine, monkeypatch, [BAD])
    assert response.status_code == 502 and len(calls) == 2, f"status {response.status_code}, {len(calls)} calls"
