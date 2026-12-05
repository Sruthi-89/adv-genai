r"""Session 8b demo: look inside the crew. Run it after step 3, inside mywork\agent_preview:

    uv run python peek_inside.py

A crew feels like magic until you see what it sends to the LLM. This demo starts a small
pretend LLM on your own computer, points YOUR crew (crew_api.py) at it, runs the crew once,
and prints every request the crew made. Nothing is sent to the internet.
"""
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

os.environ["CREWAI_TRACING_ENABLED"] = "false"
for name, value in {"MODEL": "pretend-model", "BASE_URL": "http://127.0.0.1:9/v1", "API_KEY": "not-a-real-key"}.items():
    os.environ.setdefault(name, value)

NOTE = "Ravi asks for 500000. The EMI of 27000 is 45% of his income of 60000. I am not comfortable with this."
VERDICT = '{"verdict": "REFER", "reason": "The EMI is 45% of income, above the 40% rule."}'
calls = []


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        calls.append(body)
        content = VERDICT if "Compliance" in str(body["messages"][0]["content"]) else NOTE
        reply = {"id": "x", "object": "chat.completion", "created": 0, "model": body.get("model", "m"),
                 "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
                 "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}
        data = json.dumps(reply).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


server = HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()

import crew_api
from crewai import LLM

crew_api.llm = LLM(model="pretend-model", provider="openai", base_url=f"http://127.0.0.1:{server.server_address[1]}/v1", api_key="not-a-real-key")
result = crew_api.build_crew().kickoff(inputs=crew_api.RAVI)

for number, call in enumerate(calls, start=1):
    system = str(call["messages"][0]["content"])
    user = str(call["messages"][-1]["content"])
    print(f"\nCALL {number}: {len(call['messages'])} messages, roles {[m['role'] for m in call['messages']]}")
    print("  SYSTEM (first 200 characters):")
    print("   ", system[:200].replace("\n", "\n    "))
    print("  USER begins:")
    print("   ", user.strip()[:170].replace("\n", "\n    "))
    if "context you're working with" in user:
        print("  USER also carries the context:")
        print("   ", user.split("context you're working with:")[1].strip()[:140].replace("\n", " "))
    print("  asked for a JSON schema:", "response_format" in call)

print(f"\nThe crew made {len(calls)} calls to the LLM for one application.")
print("Final result:", result.pydantic if result.pydantic is not None else result.raw)
server.shutdown()
