"""Session 7: why async matters for LLM apps. Run it, don't type it.

Three questions go to the model twice: first one by one, then all together.
The code is the same idea as mywork/async_branch.py, pointed at a real LLM
(the same HTTP call as starters/s06_raw_llm_call.py).

Run it from the adv-genai folder (it reads BASE_URL, API_KEY and MODEL from .env):
    uv run python starters/s07_llm_together.py
"""

import asyncio
import os
import time

import httpx
from dotenv import load_dotenv

load_dotenv(override=True)

URL = os.getenv("BASE_URL").rstrip("/") + "/chat/completions"
HEADERS = {"Authorization": f"Bearer {os.getenv('API_KEY')}"}
MODEL = os.getenv("MODEL")

QUESTIONS = [
    "In one sentence: what is an EMI?",
    "In one sentence: what is a credit score?",
    "In one sentence: what is FOIR in lending?",
]


async def ask(client, question):
    body = {"model": MODEL, "messages": [{"role": "user", "content": question}]}
    response = await client.post(URL, json=body, headers=HEADERS)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


async def one_by_one():
    async with httpx.AsyncClient(timeout=60) as client:
        return [await ask(client, q) for q in QUESTIONS]


async def together():
    async with httpx.AsyncClient(timeout=60) as client:
        return await asyncio.gather(*[ask(client, q) for q in QUESTIONS])


if __name__ == "__main__":
    for label, job in [("one by one", one_by_one), ("together", together)]:
        start = time.perf_counter()
        answers = asyncio.run(job())
        print(f"\n--- {label}: {time.perf_counter() - start:.1f} seconds for {len(answers)} answers")
        for q, a in zip(QUESTIONS, answers):
            print(f"Q: {q}\nA: {a[:160]}\n")
