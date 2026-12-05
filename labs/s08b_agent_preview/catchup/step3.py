# Catch-up file: Session 8b, end of step 3.
# Behind? Inside mywork\agent_preview:  copy catchup\step3.py crew_api.py
"""Session 8b: a small crew of two AI agents, behind an API."""

import os
from typing import Literal

from crewai import LLM, Agent, Crew, Task
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv(override=True)
os.environ["CREWAI_TRACING_ENABLED"] = "false"
llm = LLM(model=os.getenv("MODEL"), provider="openai", base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))


class Decision(BaseModel):
    verdict: Literal["APPROVE", "REFER"]
    reason: str


def build_crew():
    officer = Agent(
        role="Loan officer",
        goal="Write a short, fair note on a personal loan application",
        backstory="You have ten years of retail lending experience at Setu Bank.",
        llm=llm,
    )
    checker = Agent(
        role="Compliance checker",
        goal="Check a loan note against Setu Bank's rule and give the verdict",
        backstory="You know the rule by heart: the monthly EMI must not be more than 40% of the monthly income.",
        llm=llm,
    )
    note = Task(
        description="Write a note on this application: {name}, monthly income {monthly_income}, loan {loan_amount}, monthly EMI {monthly_emi}.",
        expected_output="Three sentences: who is asking, the EMI as a percentage of income, and your view.",
        agent=officer,
    )
    verdict = Task(
        description="Read the loan officer's note. Apply the 40% rule. APPROVE if the EMI is within the rule, otherwise REFER to a human.",
        expected_output="The verdict and one sentence of reason.",
        agent=checker,
        output_pydantic=Decision,
    )
    return Crew(agents=[officer, checker], tasks=[note, verdict])


RAVI = {"name": "Ravi", "monthly_income": 60000, "loan_amount": 500000, "monthly_emi": 27000}

if __name__ == "__main__":
    result = build_crew().kickoff(inputs=RAVI)
    print(result.pydantic)
