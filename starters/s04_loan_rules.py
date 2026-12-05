"""Session 4: loan_rules.py  (YOUR file)

Three customers walk up to the loan counter: Ravi, Meera and Zoya.
This file decides what each of them is told.

    Applicant            the application form: one named box per detail
    foir                 the clerk's calculation
    validate_applicant   is the form filled in properly?
    check_eligibility    approve, or refuse with a reason
    safe_check           the front desk: always answers politely
    summarise            the day's totals for a whole queue

Check one build at a time, from the adv-genai folder:
    uv run pytest tests/test_s04.py -k build1
Run it with:  uv run python mywork/loan_rules.py
"""

from dataclasses import dataclass


class InvalidApplicantError(Exception):
    """The form itself is wrong. The customer must correct it."""


class LoanRejectedError(Exception):
    """The form is fine, but the loan is declined."""


@dataclass
class Applicant:
    name: str
    monthly_income: float
    existing_emi: float
    credit_score: int
    requested_emi: float


def foir(a: Applicant) -> float:
    """Fixed Obligation to Income Ratio: all EMIs divided by income."""
    pass   # BUILD 1 (together): replace this line


def validate_applicant(a: Applicant) -> None:
    """Refuse a form that is filled in wrongly. Returns nothing when the form is fine."""
    # BUILD 2 (fill in the blanks): replace each ____ with a condition that is
    # True when the form is WRONG. Change nothing else.
    if ____:
        raise InvalidApplicantError(f"{a.name}: monthly_income must be positive")
    if ____:
        raise InvalidApplicantError(f"{a.name}: credit_score must be between 300 and 900")
    if ____:
        raise InvalidApplicantError(f"{a.name}: requested_emi must be positive")


def check_eligibility(a: Applicant, min_credit_score: int = 650, max_foir: float = 0.5) -> str:
    """Check the form, then decide. Approve with a message, or refuse with a reason."""
    # BUILD 3 (put the lines in order): every line you need is below, shuffled.
    # Type them under this comment in the right order, with the right indentation.
    #
    #     raise LoanRejectedError(f"{a.name}: FOIR {ratio:.2f} above {max_foir}")
    #     return f"{a.name}: approved, FOIR {ratio:.2f}"
    #     if a.credit_score < min_credit_score:
    #     ratio = foir(a)
    #     raise LoanRejectedError(f"{a.name}: credit score {a.credit_score} below {min_credit_score}")
    #     validate_applicant(a)
    #     if ratio > max_foir:
    pass   # BUILD 3: replace this line


def safe_check(a: Applicant) -> str:
    """The front desk. Never raises: every customer gets one polite line."""
    pass   # BUILD 4 (on your own): replace this line. Stuck? Open starters/s04_hints.md


def summarise(applicants: list[Applicant]) -> dict[str, int]:
    """Count the queue: how many approved, rejected and invalid."""
    pass   # BUILD 4 (on your own): replace this line. Stuck? Open starters/s04_hints.md


RAVI = Applicant("Ravi", monthly_income=80000, existing_emi=10000, credit_score=720, requested_emi=15000)
MEERA = Applicant("Meera", monthly_income=40000, existing_emi=5000, credit_score=600, requested_emi=10000)
ZOYA = Applicant("Zoya", monthly_income=0, existing_emi=0, credit_score=700, requested_emi=10000)
QUEUE = [RAVI, MEERA, ZOYA]

if __name__ == "__main__":
    for applicant in QUEUE:
        print(safe_check(applicant))
    print(summarise(QUEUE))
