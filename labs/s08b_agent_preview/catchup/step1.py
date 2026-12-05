# Catch-up file: Session 8b, end of step 1.
# Behind? Inside mywork\agent_preview:  copy catchup\step1.py crew_api.py
"""Session 8b: a small crew of two AI agents, behind an API."""

import os

from crewai import LLM, Agent, Crew, Task
from dotenv import load_dotenv

load_dotenv(override=True)
os.environ["CREWAI_TRACING_ENABLED"] = "false"
llm = LLM(model=os.getenv("MODEL"), provider="openai", base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))


def build_crew():
    officer = Agent(
        role="Loan officer",
        goal="Write a short, fair note on a personal loan application",
        backstory="You have ten years of retail lending experience at Setu Bank.",
        llm=llm,
    )
    note = Task(
        description="Write a note on this application: {name}, monthly income {monthly_income}, loan {loan_amount}, monthly EMI {monthly_emi}.",
        expected_output="Three sentences: who is asking, the EMI as a percentage of income, and your view.",
        agent=officer,
    )
    return Crew(agents=[officer], tasks=[note])


RAVI = {"name": "Ravi", "monthly_income": 60000, "loan_amount": 500000, "monthly_emi": 27000}

if __name__ == "__main__":
    result = build_crew().kickoff(inputs=RAVI)
    print(result.raw)
