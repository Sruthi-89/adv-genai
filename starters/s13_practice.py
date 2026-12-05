r"""Session 13 practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s13_practice.py mywork\s13_practice.py
Work in mywork\s13_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s13_practice.py -k easy
    uv run pytest tests/test_s13_practice.py -k medium
    uv run pytest tests/test_s13_practice.py -k hard
    uv run pytest tests/test_s13_practice.py            all: 6 passed

Try it with the real LLM too (from inside mywork):
    uv run uvicorn s13_practice:app --reload --port 8009      then open http://127.0.0.1:8009/docs

The job: a customer writes a review of Setu Bank's mobile app. Your endpoint asks the LLM
for the customer's mood and a score. Look back at /classify in mywork/branch_api.py.
"""
import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import AsyncOpenAI
from pydantic import BaseModel, Field, ValidationError

load_dotenv(override=True)
client = AsyncOpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))
MODEL = os.getenv("MODEL")

app = FastAPI(title="Session 13 practice")


class Review(BaseModel):
    text: str = Field(min_length=5)


# ---- EASY ------------------------------------------------------------------
# Finish the model for the LLM's answer:
#   mood:  only "happy", "neutral" or "angry" is allowed
#   score: a whole number from 1 to 5        (hint: Field(ge=1, le=5))
class Mood(BaseModel):
    pass


# ---- MEDIUM ----------------------------------------------------------------
# Write SYSTEM so that it asks for JSON with the keys "mood" and "score".
# Write POST /mood : it takes a Review, calls the LLM in JSON mode, checks the
# answer with Mood and returns it. If the answer is not valid: 502.
SYSTEM = ""


# ---- HARD ------------------------------------------------------------------
# Give the LLM one chance to repair a bad answer, exactly as in class:
# add its bad answer and the error to the messages, and ask once more.
# Still bad after the second try: 502. Never more than two calls.
