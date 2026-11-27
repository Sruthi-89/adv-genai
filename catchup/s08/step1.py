# Catch-up file: Session 8, end of step 1.
# Behind? From the adv-genai folder:  copy catchup\s08\step1.py mywork\branch_api.py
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
