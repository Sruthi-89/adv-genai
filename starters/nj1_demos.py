"""New-joiner catch-up 1: small demos you run, one at a time.

Run from the adv-genai folder:
    uv run python starters/nj1_demos.py tokens
    uv run python starters/nj1_demos.py temperature
    uv run python starters/nj1_demos.py forget
    uv run python starters/nj1_demos.py remember
    uv run python starters/nj1_demos.py chat
    uv run python starters/nj1_demos.py cutoff
    uv run python starters/nj1_demos.py errors
    uv run python starters/nj1_demos.py model
"""
import os
import sys
import time

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI

load_dotenv(override=True)
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))
MODEL = os.getenv("MODEL")
SYSTEM = {"role": "system", "content": "You are a concise assistant for a retail bank. Answer in one or two sentences."}


def ask(messages, model=MODEL, **extra):
    """Send one request and return the whole reply."""
    return client.chat.completions.create(model=model, messages=messages, **extra)


def tokens():
    """Cut three texts into tokens and count them. (The first run downloads the dictionary.)"""
    import tiktoken

    cutter = tiktoken.get_encoding("o200k_base")
    texts = [
        "Hello",
        "What is the EMI on a 10 lakh home loan for 20 years?",
        "def emi(p, r, n): return p*r*(1+r)**n/((1+r)**n-1)",
    ]
    for text in texts:
        ids = cutter.encode(text)
        pieces = [cutter.decode([i]) for i in ids]
        print(f"\nTEXT    {text}")
        print(f"PIECES  {pieces}")
        print(f"IDS     {ids}")
        print(f"COUNT   {len(text)} characters, {len(ids)} tokens")


def temperature():
    """The same request three times at temperature 0, then three times at 1."""
    question = [SYSTEM, {"role": "user", "content": "Write one short welcome line for a new savings account customer."}]
    for value in (0, 1):
        print(f"\ntemperature = {value}")
        for run in (1, 2, 3):
            reply = ask(question, temperature=value)
            print(f"  run {run}:", reply.choices[0].message.content)


def chat():
    """A real chat with a meter. Type your message; type quit to stop."""
    history = [SYSTEM]
    billed = 0
    print("Chat with the bank assistant. Type quit to stop.\n")
    while True:
        text = input("You: ").strip()
        if text.lower() == "quit":
            break
        if not text:
            continue
        history.append({"role": "user", "content": text})
        reply = ask(history)
        answer = reply.choices[0].message.content
        history.append({"role": "assistant", "content": answer})
        billed += reply.usage.prompt_tokens
        print("Bot:", answer)
        print(f"     [messages sent: {len(history) - 1} | tokens in: {reply.usage.prompt_tokens}, "
              f"out: {reply.usage.completion_tokens} | input billed so far: {billed}]\n")


def errors():
    """Three mistakes on purpose. Read each error: it tells you what is wrong."""
    question = [SYSTEM, {"role": "user", "content": "Say hello."}]
    wrong_key = OpenAI(base_url=os.getenv("BASE_URL"), api_key="this-is-not-a-real-key")
    nobody_home = OpenAI(base_url="http://localhost:9/v1", api_key="x", max_retries=0)
    attempts = [
        ("A model name that does not exist", client, "no-such-model"),
        ("A wrong key", wrong_key, MODEL),
        ("An address where nothing is listening", nobody_home, MODEL),
    ]
    for label, who, name in attempts:
        print(f"\n{label}")
        try:
            who.chat.completions.create(model=name, messages=question)
            print("  No error. That was not expected.")
        except APIStatusError as error:
            print(f"  status {error.status_code}: {str(error)[:200]}")
        except APIConnectionError as error:
            print(f"  no status at all: {error}")


def forget():
    """Two separate calls. The second call does not include the first."""
    first = ask([SYSTEM, {"role": "user", "content": "My name is Ravi and my home loan was rejected."}])
    print("CALL 1  You: My name is Ravi and my home loan was rejected.")
    print("        Bot:", first.choices[0].message.content)
    second = ask([SYSTEM, {"role": "user", "content": "What is my name, and what was rejected?"}])
    print("\nCALL 2  You: What is my name, and what was rejected?")
    print("        Bot:", second.choices[0].message.content)
    print("\nCall 2 sent 2 messages: the system message and the new question only.")


def remember():
    """The same two questions, but call 2 sends the whole history again."""
    history = [SYSTEM, {"role": "user", "content": "My name is Ravi and my home loan was rejected."}]
    first = ask(history)
    answer = first.choices[0].message.content
    print("CALL 1  You: My name is Ravi and my home loan was rejected.")
    print("        Bot:", answer)
    history.append({"role": "assistant", "content": answer})
    history.append({"role": "user", "content": "What is my name, and what was rejected?"})
    second = ask(history)
    print("\nCALL 2  You: What is my name, and what was rejected?")
    print("        Bot:", second.choices[0].message.content)
    print("\nCall 2 sent", len(history), "messages: everything said so far.")
    print("Input tokens: call 1 =", first.usage.prompt_tokens, " call 2 =", second.usage.prompt_tokens)


def cutoff():
    """The same question twice: once with room to answer, once with a small limit."""
    question = [SYSTEM, {"role": "user", "content": "Explain what a fixed deposit is."}]
    for limit in (400, 40):
        reply = ask(question, max_tokens=limit)
        choice = reply.choices[0]
        print(f"\nmax_tokens = {limit}")
        print("Bot:", choice.message.content)
        print("finish_reason =", choice.finish_reason, "  output tokens =", reply.usage.completion_tokens)


def model():
    """One question, two models. Only the model name changes."""
    other = sys.argv[2] if len(sys.argv) > 2 else "openai/gpt-oss-120b"
    question = [SYSTEM, {"role": "user", "content": "A customer shared their OTP with a caller. What should they do now?"}]
    for name in (MODEL, other):
        start = time.perf_counter()
        reply = ask(question, model=name)
        seconds = time.perf_counter() - start
        print(f"\nMODEL   {name}")
        print("Bot:", reply.choices[0].message.content)
        print(f"{seconds:.1f} seconds, {reply.usage.prompt_tokens} tokens in, {reply.usage.completion_tokens} tokens out")


DEMOS = {"tokens": tokens, "temperature": temperature, "forget": forget, "remember": remember,
         "chat": chat, "cutoff": cutoff, "errors": errors, "model": model}

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    if name not in DEMOS:
        print("Choose one of:", ", ".join(DEMOS))
        sys.exit(1)
    DEMOS[name]()
