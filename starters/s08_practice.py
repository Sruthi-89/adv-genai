r"""Session 8 practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s08_practice.py mywork\s08_practice.py
Work in mywork\s08_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s08_practice.py -k easy
    uv run pytest tests/test_s08_practice.py -k medium
    uv run pytest tests/test_s08_practice.py -k hard
    uv run pytest tests/test_s08_practice.py            all: 6 passed

Try it in the browser too (from inside mywork):
    uv run uvicorn s08_practice:app --reload --port 8009      then open http://127.0.0.1:8009/docs

Look back at mywork/branch_api.py from class: every answer uses something you typed there.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Session 8 practice")

CUSTOMERS = {
    "SB1001": {"name": "Ravi Kumar", "branch": "Hyderabad"},
    "SB1002": {"name": "Priya Sharma", "branch": "Mumbai"},
    "SB1003": {"name": "Aman Verma", "branch": "Hyderabad"},
}


# ---- EASY ------------------------------------------------------------------
# GET /about  returns exactly  {"bank": "Setu Bank", "customers": 3}
# (count the customers with len(CUSTOMERS), do not type the 3)


# ---- MEDIUM ----------------------------------------------------------------
# GET /customers/{customer_id}
#   known id   -> 200 and {"id": "SB1001", "name": "Ravi Kumar", "branch": "Hyderabad"}
#   unknown id -> 404 with a detail that contains the id


# ---- HARD ------------------------------------------------------------------
# POST /emi   with a JSON body checked by a Pydantic model called EmiInput:
#   principal: int, more than 0
#   annual_rate: float, more than 0 (percent per year, for example 9)
#   months: int, more than 0
# It returns {"emi": <the monthly payment, rounded to a whole rupee>}
#
#   r = annual_rate / 12 / 100
#   emi = principal * r * (1 + r) ** months / ((1 + r) ** months - 1)
#
# A bad body (for example months = 0) must answer 422 without any code from you.
