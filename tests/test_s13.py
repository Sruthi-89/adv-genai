"""Session 13 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s13.py -k step3     only what you built in step 3
    uv run pytest tests/test_s13.py              everything: 9 passed

The tests read YOUR file: mywork/branch_api.py
They do NOT call the real LLM. They put a pretend LLM in its place that gives the answers
each test needs, so the tests cost nothing, need no internet and give the same result every time.
"""
import os
import sys
import warnings
from pathlib import Path
from types import SimpleNamespace

import pytest

with warnings.catch_warnings():          # the test client prints a harmless notice about its HTTP library
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))
os.environ.setdefault("API_KEY", "not-a-real-key")     # only used if you have no .env file

GOOD = '{"category": "Card", "urgency": "high"}'
BAD = '{"category": "Billing", "urgency": "high"}'       # "Billing" is not one of our four categories
TEXT = "My debit card was charged twice for the same grocery bill on Saturday."


class PretendLLM:
    """Stands in for the real client. It answers from a list and remembers every call."""

    def __init__(self, answers):
        self.answers = list(answers)
        self.calls = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    async def create(self, **kwargs):
        kwargs["messages"] = [dict(m) for m in kwargs.get("messages", [])]     # a copy, as it was at this call
        self.calls.append(kwargs)
        answer = self.answers.pop(0) if len(self.answers) > 1 else self.answers[0]
        if isinstance(answer, Exception):
            raise answer
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer))])


@pytest.fixture(scope="module")
def api():
    if not (MYWORK / "branch_api.py").exists():
        pytest.fail("mywork/branch_api.py not found. Start from the finished Session 8 file: "
                    "copy catchup\\s13\\step0.py mywork\\branch_api.py")
    import branch_api
    if not hasattr(branch_api, "client"):
        pytest.fail("there is no  client = AsyncOpenAI(...)  in your file. It is added in step 1. "
                    "Catch up: copy catchup\\s13\\step1.py mywork\\branch_api.py")
    return branch_api


def ask(api, monkeypatch, answers, text=TEXT, step=1):
    """Put a pretend LLM in place, send one complaint to POST /classify, return (response, pretend LLM)."""
    llm = PretendLLM(answers)
    monkeypatch.setattr(api, "client", llm)
    response = TestClient(api.app, raise_server_exceptions=False).post("/classify", json={"text": text})
    if response.status_code in (404, 405):
        pytest.fail("POST /classify is not in your API yet. It is added in step 1. "
                    "Check the spelling of the path, or catch up: copy catchup\\s13\\step1.py mywork\\branch_api.py")
    return response, llm


def test_step1_the_complaint_reaches_the_llm(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [GOOD])
    assert response.status_code == 200, f"POST /classify answered {response.status_code}, expected 200"
    assert len(llm.calls) >= 1, "your endpoint did not call the LLM"
    call = llm.calls[0]
    assert call.get("model") == api.MODEL, "pass  model=MODEL  to the LLM call"
    roles = [m["role"] for m in call["messages"]]
    assert roles[:2] == ["system", "user"], f"the messages should start with system, then user; got {roles}"
    assert TEXT in call["messages"][1]["content"], "the user message should carry the complaint text"


def test_step1_a_short_complaint_is_refused_before_the_llm(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [GOOD], text="help")
    assert response.status_code == 422, f"a 4-letter complaint got {response.status_code}, expected 422 (min_length=10)"
    assert llm.calls == [], "the LLM was called for a complaint that should have been refused at the door"


def test_step2_json_mode_is_switched_on(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [GOOD])
    call = llm.calls[0]
    assert call.get("response_format") == {"type": "json_object"}, \
        'JSON mode is not on yet. It is added in step 2:  response_format={"type": "json_object"}'
    assert "json" in call["messages"][0]["content"].lower(), "the system message must ask for JSON (step 2)"


def test_step3_a_valid_answer_comes_back_as_two_fields(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [GOOD])
    assert response.status_code == 200
    assert response.json() == {"category": "Card", "urgency": "high"}, \
        f"expected the two checked fields, got {response.json()}. The Classification model is added in step 3."


def test_step3_an_answer_that_is_never_valid_gives_502(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [BAD])
    assert response.status_code == 502, \
        f'the LLM said "Billing" every time and the caller got {response.status_code}, expected 502 (step 3)'


def test_step4_one_bad_answer_is_repaired(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [BAD, GOOD])
    assert response.status_code == 200, \
        f"bad answer, then a good one: the caller got {response.status_code}, expected 200. The repair is added in step 4."
    assert len(llm.calls) == 2, f"expected 2 calls to the LLM (the first try and one repair), got {len(llm.calls)}"
    second = llm.calls[1]["messages"]
    assert len(second) == 4, f"the repair call should carry 4 messages (system, user, assistant, user), got {len(second)}"
    assert second[2] == {"role": "assistant", "content": BAD}, "the third message should be the LLM's own bad answer"
    assert "billing" in second[3]["content"].lower() or "category" in second[3]["content"].lower(), \
        "the fourth message should tell the LLM what was wrong (put the error in it)"


def test_step4_never_more_than_two_calls(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [BAD])
    assert response.status_code == 502
    assert len(llm.calls) == 2, f"when every answer is bad there should be exactly 2 calls, got {len(llm.calls)} (step 4)"


def test_step4_a_good_first_answer_costs_one_call(api, monkeypatch):
    response, llm = ask(api, monkeypatch, [GOOD])
    assert len(llm.calls) == 1, f"a good first answer should cost 1 call, got {len(llm.calls)}"


def test_step5_when_the_llm_is_down_the_caller_gets_502(api, monkeypatch):
    import httpx
    from openai import APIConnectionError
    down = APIConnectionError(request=httpx.Request("POST", "http://llm.invalid/chat/completions"))
    response, llm = ask(api, monkeypatch, [down])
    assert response.status_code == 502, \
        f"the LLM could not be reached and the caller got {response.status_code}, expected 502. It is added in step 5."
    assert "detail" in response.json()
