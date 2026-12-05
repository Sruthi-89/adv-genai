"""Session 8b checkpoint. Run it inside your mywork\\agent_preview folder:

    uv run pytest -k step2      only what you built in step 2
    uv run pytest               everything: 7 passed

The tests read YOUR file: crew_api.py
They start a small pretend LLM on your own computer and point your crew at it,
so nothing is sent to the internet and the result is the same every time.
"""
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
for name, value in {"MODEL": "pretend-model", "BASE_URL": "http://127.0.0.1:9/v1", "API_KEY": "not-a-real-key"}.items():
    os.environ.setdefault(name, value)                      # only used if you have no .env file
os.environ["CREWAI_TRACING_ENABLED"] = "false"

NOTE = "Ravi asks for 500000. The EMI of 27000 is 45% of his income of 60000. I am not comfortable with this."
GOOD = '{"verdict": "REFER", "reason": "The EMI is 45% of income, above the 40% rule."}'
RAVI = {"name": "Ravi", "monthly_income": 60000, "loan_amount": 500000, "monthly_emi": 27000}


class PretendLLM:
    """A tiny local server that speaks the same language as Groq. It remembers every request."""

    def __init__(self):
        self.calls = []
        self.checker_answer = GOOD
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                outer.calls.append(body)
                system = str(body["messages"][0]["content"])
                content = outer.checker_answer if "Compliance" in system else NOTE
                reply = {"id": "x", "object": "chat.completion", "created": 0, "model": body.get("model", "m"),
                         "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
                         "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}
                data = json.dumps(reply).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}/v1"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()


@pytest.fixture(scope="module")
def mine():
    if not (HERE / "crew_api.py").exists():
        pytest.fail("crew_api.py not found in this folder. Create it (step 1), or catch up: copy catchup\\step1.py crew_api.py")
    import crew_api
    if not hasattr(crew_api, "build_crew"):
        pytest.fail("there is no  def build_crew():  in your file. It is added in step 1.")
    return crew_api


@pytest.fixture()
def llm(mine, monkeypatch):
    from crewai import LLM
    pretend = PretendLLM()
    monkeypatch.setattr(mine, "llm", LLM(model="pretend-model", provider="openai", base_url=pretend.url, api_key="not-a-real-key"))
    yield pretend
    pretend.server.shutdown()


def text_of(call, which):
    return str(call["messages"][which]["content"])


def test_step1_one_agent_writes_a_note(mine, llm):
    result = mine.build_crew().kickoff(inputs=RAVI)
    assert len(llm.calls) >= 1, "the crew did not call the LLM"
    first = llm.calls[0]
    assert "Loan officer" in text_of(first, 0), "the first agent's role should be  Loan officer"
    assert "Ravi" in text_of(first, -1) and "60000" in text_of(first, -1), \
        "the task description should carry the application: use {name}, {monthly_income} ... in the description"
    assert result.tasks_output[0].raw == NOTE


def test_step2_two_agents_two_tasks(mine):
    crew = mine.build_crew()
    assert len(crew.agents) == 2 and len(crew.tasks) == 2, \
        f"expected 2 agents and 2 tasks, found {len(crew.agents)} and {len(crew.tasks)}. The checker is added in step 2."


def test_step2_the_note_is_handed_to_the_checker(mine, llm):
    mine.build_crew().kickoff(inputs=RAVI)
    checker_calls = [c for c in llm.calls if "Compliance" in text_of(c, 0)]
    assert checker_calls, "no call was made for the Compliance checker (step 2)"
    assert NOTE in text_of(checker_calls[0], -1), "the checker should receive the loan officer's note as its context"


def test_step3_the_result_is_a_decision(mine, llm):
    result = mine.build_crew().kickoff(inputs=RAVI)
    assert result.pydantic is not None, "result.pydantic is empty. Add  output_pydantic=Decision  to the last task (step 3)."
    assert result.pydantic.verdict == "REFER" and "40%" in result.pydantic.reason


def test_step4_the_api_returns_the_decision(mine, llm):
    from fastapi.testclient import TestClient
    if not hasattr(mine, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in your file. It is added in step 4.")
    response = TestClient(mine.app).post("/review", json=RAVI)
    assert response.status_code == 200, f"POST /review answered {response.status_code}"
    assert response.json() == {"verdict": "REFER", "reason": "The EMI is 45% of income, above the 40% rule."}


def test_step4_a_bad_application_never_reaches_the_crew(mine, llm):
    from fastapi.testclient import TestClient
    if not hasattr(mine, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in your file. It is added in step 4.")
    response = TestClient(mine.app).post("/review", json={**RAVI, "monthly_income": 0})
    assert response.status_code == 422, f"an income of 0 got {response.status_code}, expected 422"
    assert llm.calls == [], "the crew was started for an application that should have been refused at the door"


def test_step4_a_crew_that_fails_gives_502(mine, monkeypatch):
    from fastapi.testclient import TestClient
    if not hasattr(mine, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in your file. It is added in step 4.")

    class BrokenCrew:
        async def akickoff(self, inputs):
            raise RuntimeError("the LLM could not be reached")

    monkeypatch.setattr(mine, "build_crew", lambda: BrokenCrew())
    response = TestClient(mine.app, raise_server_exceptions=False).post("/review", json=RAVI)
    assert response.status_code == 502, f"the crew failed and the caller got {response.status_code}, expected 502"
