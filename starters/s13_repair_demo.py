r"""Session 13 demo: watch the repair happen. Run it after step 4, from the adv-genai folder:

    uv run python starters\s13_repair_demo.py

A real LLM rarely gives a bad answer when you want one. So this demo puts a pretend LLM in
place of the real one in YOUR mywork\branch_api.py. The pretend LLM answers "Billing" the first
time (not one of our four categories) and "Card" the second time. Nothing is sent to the internet.
"""
import os
import sys
import warnings
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mywork"))
os.environ.setdefault("API_KEY", "not-a-real-key")

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

import branch_api

ANSWERS = ['{"category": "Billing", "urgency": "high"}', '{"category": "Card", "urgency": "high"}']
calls = []


async def pretend_create(**kwargs):
    calls.append([dict(m) for m in kwargs["messages"]])
    answer = ANSWERS[min(len(calls), len(ANSWERS)) - 1]
    print(f"\nCALL {len(calls)} to the LLM carried {len(kwargs['messages'])} messages:")
    for m in kwargs["messages"]:
        print(f"   {m['role']:<9} {m['content'][:110]!r}")
    print(f"   the LLM answered: {answer}")
    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer))])


branch_api.client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=pretend_create)))
response = TestClient(branch_api.app).post(
    "/classify", json={"text": "My debit card was charged twice for the same grocery bill on Saturday."})
print(f"\nThe caller received: {response.status_code} {response.json()}")
print(f"Calls to the LLM: {len(calls)}")
