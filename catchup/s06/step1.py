# Catch-up file: Session 6, end of step 1.
# Behind? From the adv-genai folder:  copy catchup\s06\step1.py mywork\head_office_client.py
"""Session 6: our branch talks to the head office over HTTP."""

import json
import time

import httpx

BASE_URL = "http://127.0.0.1:8006"
KEY = "demo-key"


def parse_rate(text):
    data = json.loads(text)
    return data["rate"]


if __name__ == "__main__":
    print(parse_rate('{"from": "USD", "to": "INR", "rate": 84.5}'))
