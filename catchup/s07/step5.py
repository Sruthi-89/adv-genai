# Catch-up file: Session 7, end of step 5.
# Behind? From the adv-genai folder:  copy catchup\s07\step5.py mywork\async_branch.py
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


async def get_rate(client, frm):
    response = await client.get("/rates", params={"from": frm, "to": "INR"})
    response.raise_for_status()
    return response.json()["rate"]


async def rates_in_turn(base_url, key, currencies):
    headers = {"Authorization": f"Bearer {key}"}
    async with httpx.AsyncClient(base_url=base_url, headers=headers) as client:
        rates = []
        for frm in currencies:
            rates.append(await get_rate(client, frm))
        return rates


async def rates_together(base_url, key, currencies):
    headers = {"Authorization": f"Bearer {key}"}
    async with httpx.AsyncClient(base_url=base_url, headers=headers) as client:
        jobs = [get_rate(client, frm) for frm in currencies]
        return await asyncio.gather(*jobs)


async def send(client, app):
    response = await client.post("/applications", json=app.model_dump())
    response.raise_for_status()
    return response.json()["id"]


async def send_all(base_url, key, rows):
    apps = []
    for row in rows:
        app = check(row)
        if app is not None:
            apps.append(app)
    headers = {"Authorization": f"Bearer {key}"}
    async with httpx.AsyncClient(base_url=base_url, headers=headers) as client:
        jobs = [send(client, app) for app in apps]
        return await asyncio.gather(*jobs)


if __name__ == "__main__":
    print(Application(name="Ravi", amount="20000"))
    print(check({"name": "", "amount": 5000}))
    currencies = ["USD", "EUR", "GBP", "AED", "SGD"]
    start = time.perf_counter()
    print(asyncio.run(rates_in_turn(BASE_URL, KEY, currencies)))
    print(f"one by one: {time.perf_counter() - start:.1f} seconds")
    start = time.perf_counter()
    print(asyncio.run(rates_together(BASE_URL, KEY, currencies)))
    print(f"together: {time.perf_counter() - start:.1f} seconds")
    rows = [
        {"name": "Ravi", "amount": "20000"},
        {"name": "Meera", "amount": 0},
        {"name": "Zoya", "amount": 15000},
    ]
    print(asyncio.run(send_all(BASE_URL, KEY, rows)))
