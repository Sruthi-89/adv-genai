"""Session 8 demo: the same small server written with Starlette only. Run it, don't type it.

Starlette is the web toolkit that FastAPI is built on. This file shows what
FastAPI adds: here we read the request and check every input by hand.

Run it from the adv-genai folder:
    uv run uvicorn s08_starlette_demo:app --app-dir starters --port 8007
Then open:
    http://127.0.0.1:8007/health
    http://127.0.0.1:8007/rates/USD
    http://127.0.0.1:8007/docs        (there is no docs page: 404)
"""

from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route

RATES = {"USD": 84.5, "EUR": 91.2, "GBP": 107.3}


async def health(request):
    return JSONResponse({"status": "ok"})


async def get_rate(request):
    currency = request.path_params["currency"]          # we take it out of the path ourselves
    if currency not in RATES:
        return JSONResponse({"detail": f"no rate for {currency}"}, status_code=404)
    return JSONResponse({"currency": currency, "rate": RATES[currency]})


async def create_application(request):
    data = await request.json()                         # we read the body ourselves
    # ... and we check every box ourselves
    if not isinstance(data.get("name"), str) or len(data["name"]) < 1:
        return JSONResponse({"detail": "name must be text with at least 1 character"}, status_code=422)
    try:
        amount = int(data.get("amount"))
    except (TypeError, ValueError):
        return JSONResponse({"detail": "amount must be a whole number"}, status_code=422)
    if amount <= 0:
        return JSONResponse({"detail": "amount must be greater than 0"}, status_code=422)
    return JSONResponse({"id": "BR-1", "name": data["name"], "amount": amount}, status_code=201)


app = Starlette(routes=[
    Route("/health", health),
    Route("/rates/{currency}", get_rate),
    Route("/applications", create_application, methods=["POST"]),
])
