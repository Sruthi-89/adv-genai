# Catch-up file: Session 7, end of step 2.
# Behind? From the adv-genai folder:  copy catchup\s07\step2.py mywork\async_branch.py
"""Session 7: check every application, then ask the head office many things at once."""

import asyncio
import time

import httpx
from pydantic import BaseModel, Field, ValidationError

BASE_URL = "http://127.0.0.1:8006"
KEY = "demo-key"


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


def check(data):
    try:
        return Application(**data)
    except ValidationError as err:
        print("refused:", err.errors()[0]["msg"])
        return None


if __name__ == "__main__":
    print(Application(name="Ravi", amount="20000"))
    print(check({"name": "", "amount": 5000}))
