# Catch-up file: Session 13, the starting point (the finished Session 8 file).
# No branch_api.py from Session 8? From the adv-genai folder:  copy catchup\s13\step0.py mywork\branch_api.py
"""Session 8: our branch becomes a service that other systems can call."""

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

HEAD_OFFICE = "http://127.0.0.1:8006"
KEY = "demo-key"
RATES = {"USD": 84.5, "EUR": 91.2, "GBP": 107.3}

app = FastAPI(title="Setu Bank Branch API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/rates/{currency}")
def get_rate(currency: str):
    if currency not in RATES:
        raise HTTPException(status_code=404, detail=f"no rate for {currency}")
    return {"currency": currency, "rate": RATES[currency]}


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


applications = []


@app.post("/applications", status_code=201)
def create_application(application: Application):
    applications.append(application)
    return {"id": f"BR-{len(applications)}", "name": application.name, "amount": application.amount}


@app.get("/quote")
async def quote(amount: int, currency: str = "USD"):
    headers = {"Authorization": f"Bearer {KEY}"}
    try:
        async with httpx.AsyncClient(base_url=HEAD_OFFICE, headers=headers) as client:
            response = await client.get("/rates", params={"from": currency, "to": "INR"})
    except httpx.ConnectError:
        raise HTTPException(status_code=502, detail="the head office is not answering")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"the head office has no rate for {currency}")
    response.raise_for_status()
    rate = response.json()["rate"]
    return {"amount": amount, "currency": currency, "rate": rate, "rupees": round(amount * rate)}
