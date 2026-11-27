# Catch-up file: Session 8, end of step 3.
# Behind? From the adv-genai folder:  copy catchup\s08\step3.py mywork\branch_api.py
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
