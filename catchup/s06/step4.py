# Catch-up file: Session 6, end of step 4.
# Behind? From the adv-genai folder:  copy catchup\s06\step4.py mywork\head_office_client.py
"""Session 6: our branch talks to the head office over HTTP."""

import json
import time

import httpx

BASE_URL = "http://127.0.0.1:8006"
KEY = "demo-key"


class AuthError(Exception):
    """401: the head office did not accept our key."""


def parse_rate(text):
    data = json.loads(text)
    return data["rate"]


def get_rate(base_url, key, frm, to):
    headers = {"Authorization": f"Bearer {key}"}
    params = {"from": frm, "to": to}
    response = httpx.get(f"{base_url}/rates", params=params, headers=headers)
    if response.status_code == 401:
        raise AuthError("the head office did not accept our key")
    response.raise_for_status()
    return response.json()["rate"]


def submit_application(base_url, key, name, amount):
    headers = {"Authorization": f"Bearer {key}"}
    form = {"name": name, "amount": amount}
    response = httpx.post(f"{base_url}/applications", json=form, headers=headers)
    response.raise_for_status()
    return response.json()["id"]


if __name__ == "__main__":
    print(parse_rate('{"from": "USD", "to": "INR", "rate": 84.5}'))
    rate = get_rate(BASE_URL, KEY, "USD", "INR")
    print("1 USD =", rate, "INR")
    app_id = submit_application(BASE_URL, KEY, "Ravi", round(20000 * rate))
    print("Application sent:", app_id)
