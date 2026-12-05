"""NumPy for AI: the LLM sorts Setu Bank complaints, NumPy marks its work.

Copy it into your mywork folder, next to setu_complaints.csv, then run it from inside mywork
(it reads BASE_URL, API_KEY and MODEL from the .env in the adv-genai folder above):
    cd mywork
    uv run --with pandas python complaints_lab.py

Part 1 asks the model once per complaint and saves the answers to
setu_complaint_results.csv. Running the file again reuses that file, so you
do not pay for the same calls twice. To ask the model again:
    uv run --with pandas python complaints_lab.py --rerun
"""

import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

HERE = Path(__file__).parent
COMPLAINTS = HERE / "setu_complaints.csv"
RESULTS = HERE / "setu_complaint_results.csv"

CATEGORIES = ["Card", "Loan", "Account", "Digital"]
PROMPT = (
    "You sort customer complaints for Setu Bank into one category.\n"
    "Card: debit or credit cards, ATMs, PINs, card transactions.\n"
    "Loan: loans, EMIs, loan interest rates, loan applications.\n"
    "Account: savings or current accounts, balances, fees, statements, KYC.\n"
    "Digital: the mobile app, net banking, UPI, OTPs, the website.\n"
    "Reply with exactly one word: Card, Loan, Account or Digital.\n\n"
    "Complaint: {text}"
)

# Groq's price for gpt-oss-20b, USD per 1 million tokens (the same price card as Session 9)
PRICE_IN, PRICE_OUT = 0.075, 0.30
USD_TO_INR = 94.0


# ---------------------------------------------------------------- Part 1: the LLM
def classify(client, model, text):
    """Ask the model for one category. Returns label, prompt tokens, completion tokens, seconds."""
    start = time.perf_counter()
    reply = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[{"role": "user", "content": PROMPT.format(text=text)}],
    )
    seconds = time.perf_counter() - start
    answer = (reply.choices[0].message.content or "").strip()
    label = next((c for c in CATEGORIES if c.lower() in answer.lower()), "Unknown")
    return label, reply.usage.prompt_tokens, reply.usage.completion_tokens, round(seconds, 2)


def run_model():
    load_dotenv(override=True)
    client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"), max_retries=5)
    model = os.getenv("MODEL")
    complaints = pd.read_csv(COMPLAINTS)
    rows = []
    for _, c in complaints.iterrows():
        label, p_tok, c_tok, secs = classify(client, model, c["Complaint"])
        print(f"{c['ComplaintID']}  {label:<8} {secs:>5} s")
        rows.append({"Predicted": label, "PromptTokens": p_tok,
                     "CompletionTokens": c_tok, "Seconds": secs})
    results = pd.concat([complaints, pd.DataFrame(rows)], axis=1)
    results["Model"] = model
    results.to_csv(RESULTS, index=False)
    print(f"\nSaved {len(results)} answers to {RESULTS.name}\n")


# ---------------------------------------------------------------- Part 2: NumPy marks it
def score():
    results = pd.read_csv(RESULTS)
    ids = results["ComplaintID"].to_numpy()
    truth = results["TrueCategory"].to_numpy()
    pred = results["Predicted"].to_numpy()
    p_tok = results["PromptTokens"].to_numpy()
    c_tok = results["CompletionTokens"].to_numpy()
    secs = results["Seconds"].to_numpy()

    print("Model:", results["Model"].iloc[0])

    # 1. Accuracy: a comparison gives True/False, and the mean of True/False is the share of True
    correct = pred == truth
    print("--- Accuracy ---")
    print("Correct:", correct.sum(), "of", correct.size, "  Accuracy:", correct.mean())

    # 2. Accuracy per category: filter with a mask, exactly like Section 7
    for cat in CATEGORIES:
        mask = truth == cat
        print(f"{cat:<8} {correct[mask].mean():.2f}")

    # 3. Which ones did it get wrong?  ~ flips True and False
    print("--- Wrong answers ---")
    for i in np.where(~correct)[0]:
        print(ids[i], "expected", truth[i], "got", pred[i])

    # 4. Cost: vectorised arithmetic on two token arrays, then a sum
    cost = (p_tok * PRICE_IN + c_tok * PRICE_OUT) / 1_000_000 * USD_TO_INR
    print("--- Cost (Rs) ---")
    print("Tokens in / out :", p_tok.sum(), "/", c_tok.sum())
    print("Total for 20    :", round(cost.sum(), 4))
    print("Per complaint   :", round(cost.mean(), 6))
    print("Per 1 lakh      :", round(cost.mean() * 100_000, 2))

    # 5. Speed: percentiles, the way production teams report latency
    p50, p95 = np.percentile(secs, [50, 95])
    print("--- Seconds per answer ---")
    print("p50:", round(p50, 2), "  p95:", round(p95, 2), "  slowest:", ids[secs.argmax()], secs.max())


if __name__ == "__main__":
    if "--rerun" in sys.argv or not RESULTS.exists():
        run_model()
    score()
