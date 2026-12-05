"""Session 4 checkpoint. Run from the adv-genai folder.

    uv run pytest tests/test_s04.py -k build1     one build at a time
    uv run pytest tests/test_s04.py               everything: 8 passed

The tests read YOUR file: mywork/loan_rules.py
"""
import sys
from pathlib import Path

import pytest

MYWORK = Path(__file__).resolve().parent.parent / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def lr():
    if not (MYWORK / "loan_rules.py").exists():
        pytest.fail("mywork/loan_rules.py not found. Copy starters/s04_loan_rules.py "
                    "to mywork/loan_rules.py first (README, Session 4, step 2).")
    import loan_rules
    return loan_rules


def person(lr, **changes):
    """Ravi's form, with any boxes you want to change."""
    form = dict(name="Ravi", monthly_income=80000, existing_emi=10000,
                credit_score=720, requested_emi=15000)
    form.update(changes)
    return lr.Applicant(**form)


def run(fn, what):
    """Call fn. Turn the two beginner slips into a plain message."""
    try:
        return fn()
    except NameError as e:
        if "____" in str(e):
            pytest.fail(f"{what}: there is still a ____ blank to fill in.")
        raise


def must_refuse(fn, slip, why):
    """fn must raise the exception `slip`."""
    try:
        run(fn, why)
    except slip:
        return
    except Exception as e:
        pytest.fail(f"{why}, so this should raise {slip.__name__}. "
                    f"It raised {type(e).__name__} instead: {e}")
    pytest.fail(f"{why}, so this should raise {slip.__name__}. Nothing was raised.")


# ---- Build 1 ---------------------------------------------------------------

def test_build1_foir(lr):
    got = lr.foir(person(lr, monthly_income=50000, existing_emi=5000, requested_emi=5000))
    assert got is not None, "foir returned None. Did you forget the word return?"
    assert got == pytest.approx(0.2), f"EMIs 5,000 + 5,000 on income 50,000 is 0.2, but foir gave {got}"
    assert lr.foir(person(lr)) == pytest.approx(0.3125), "Ravi: (10,000 + 15,000) / 80,000 is 0.3125"


# ---- Build 2 ---------------------------------------------------------------

def test_build2_a_good_form_is_accepted(lr):
    try:
        run(lambda: lr.validate_applicant(person(lr)), "validate_applicant")
    except lr.InvalidApplicantError as e:
        pytest.fail(f"Ravi's form is fine, but validate_applicant refused it: {e}")


def test_build2_zero_income_is_refused(lr):
    must_refuse(lambda: lr.validate_applicant(person(lr, monthly_income=0)),
                lr.InvalidApplicantError, "An income of 0 is a wrongly filled form")
    must_refuse(lambda: lr.validate_applicant(person(lr, monthly_income=-5000)),
                lr.InvalidApplicantError, "A negative income is a wrongly filled form")


def test_build2_bad_score_or_emi_is_refused(lr):
    must_refuse(lambda: lr.validate_applicant(person(lr, credit_score=950)),
                lr.InvalidApplicantError, "A credit score of 950 is outside 300 to 900")
    must_refuse(lambda: lr.validate_applicant(person(lr, credit_score=250)),
                lr.InvalidApplicantError, "A credit score of 250 is outside 300 to 900")
    must_refuse(lambda: lr.validate_applicant(person(lr, requested_emi=0)),
                lr.InvalidApplicantError, "A requested EMI of 0 is a wrongly filled form")
    for score in (300, 900):
        try:
            lr.validate_applicant(person(lr, credit_score=score))
        except lr.InvalidApplicantError:
            pytest.fail(f"A credit score of exactly {score} is allowed, but it was refused.")


# ---- Build 3 ---------------------------------------------------------------

def test_build3_good_applicants_are_approved(lr):
    got = run(lambda: lr.check_eligibility(person(lr)), "check_eligibility")
    assert got is not None, "check_eligibility returned None. Is the return line in place?"
    assert got == "Ravi: approved, FOIR 0.31"
    at_limit = person(lr, monthly_income=100000, existing_emi=30000, requested_emi=20000)
    assert lr.check_eligibility(at_limit) == "Ravi: approved, FOIR 0.50", \
        "A FOIR of exactly 0.50 is allowed: refuse only when it is ABOVE the limit"


def test_build3_the_right_refusal_is_raised(lr):
    must_refuse(lambda: lr.check_eligibility(person(lr, credit_score=600)),
                lr.LoanRejectedError, "A score of 600 is below 650")
    must_refuse(lambda: lr.check_eligibility(person(lr, requested_emi=45000)),
                lr.LoanRejectedError, "EMIs of 55,000 on income 80,000 give a FOIR of 0.69, above 0.5")
    must_refuse(lambda: lr.check_eligibility(person(lr, monthly_income=0)),
                lr.InvalidApplicantError, "An income of 0 is a wrong form, not a declined loan: check the form first")


# ---- Build 4 ---------------------------------------------------------------

def test_build4_safe_check_always_answers(lr):
    assert lr.safe_check(person(lr)) == "Ravi: approved, FOIR 0.31"
    assert lr.safe_check(person(lr, credit_score=600)) == "Rejected: Ravi: credit score 600 below 650"
    assert lr.safe_check(person(lr, monthly_income=0)) == "Cannot process: Ravi: monthly_income must be positive"


def test_build4_summarise_counts_the_queue(lr):
    queue = [person(lr, name="Ravi"), person(lr, name="Asha"),
             person(lr, name="Meera", credit_score=600), person(lr, name="Zoya", monthly_income=0)]
    assert lr.summarise(queue) == {"approved": 2, "rejected": 1, "invalid": 1}
    assert lr.summarise([]) == {"approved": 0, "rejected": 0, "invalid": 0}
