"""Session 7 practice: after class, on your own. Three levels: easy, medium, hard.

First copy this file into your own folder (from adv-genai):
    copy starters\s07_practice.py mywork\s07_practice.py
Work in mywork\s07_practice.py. Then check it from the adv-genai folder:
    uv run pytest tests/test_s07_practice.py -k easy
    uv run pytest tests/test_s07_practice.py -k medium
    uv run pytest tests/test_s07_practice.py -k hard
    uv run pytest tests/test_s07_practice.py            all: 6 passed

Look back at mywork/async_branch.py from class: every answer uses something you typed there.
"""

import asyncio

import httpx
from pydantic import BaseModel, Field, ValidationError


# ---- EASY ------------------------------------------------------------------
class Customer(BaseModel):
    """A bank customer.

    name: text with at least 1 character
    credit_score: a whole number from 300 to 900 (use Field(ge=300, le=900))
    """
    pass  # delete this line and write the two fields


# ---- MEDIUM ----------------------------------------------------------------
def count_valid(rows):
    """rows is a list of dicts. Return a pair (good, bad):
    how many rows make a valid Customer, and how many raise ValidationError.

    count_valid([{"name": "Ravi", "credit_score": 720},
                 {"name": "Meera", "credit_score": 100}])   ->  (1, 1)
    """
    pass  # delete this line and write the function


# ---- HARD ------------------------------------------------------------------
async def get_page(client, page):
    """GET /branches?page=<page> and return the list under "branches"."""
    pass  # delete this line and write the function


async def branches_together(base_url, key, pages):
    """Fetch every page in pages AT THE SAME TIME (asyncio.gather) and return
    ONE flat list of branch names, in page order.

    branches_together(url, "demo-key", [1, 2, 3])  ->  all 8 branch names
    Hint: gather gives a list of lists. Join them with a for loop and .extend().
    """
    pass  # delete this line and write the function


if __name__ == "__main__":
    print(count_valid([{"name": "Ravi", "credit_score": 720}, {"name": "Meera", "credit_score": 100}]))
    print(asyncio.run(branches_together("http://127.0.0.1:8006", "demo-key", [1, 2, 3])))
