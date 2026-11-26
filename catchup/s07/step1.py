# Catch-up file: Session 7, end of step 1.
# Behind? From the adv-genai folder:  copy catchup\s07\step1.py mywork\async_branch.py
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


if __name__ == "__main__":
    print(Application(name="Ravi", amount="20000"))
