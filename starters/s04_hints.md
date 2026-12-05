# Session 4 hints

Read one hint, close this file, and try again. Open the next hint only if you are still stuck after two minutes.

## Build 2 · validate_applicant (fill in the blanks)

**Hint 1 (the idea).** Each blank is a condition that is True when the form is WRONG. Read the message on the next line: it tells you what "right" looks like, so write the opposite.

**Hint 2 (in words).** First blank: the income is zero or less. Second blank: the score is below 300 or above 900. Third blank: the requested EMI is zero or less.

**Hint 3 (nearly code).** `a.monthly_income <= 0` is the first one. The second joins two comparisons with `or`.

## Build 3 · check_eligibility (put the lines in order)

**Hint 1 (the idea).** Do what a clerk does: check the form, do the calculation, look for a reason to refuse, and approve only if there was none.

**Hint 2 (in words).** The form check comes first. `ratio` must be calculated before any line that uses it. Each `raise` sits under the `if` that explains it. `return` is the last line.

**Hint 3 (nearly code).** The order is: `validate_applicant(a)`, `ratio = foir(a)`, the credit-score `if` with its `raise` indented under it, the FOIR `if` with its `raise` indented under it, `return ...`.

## Build 4 · safe_check

**Hint 1 (the idea).** This is the front desk. It asks the clerk (`check_eligibility`) and passes on the answer. If the clerk refuses, it turns the refusal slip into one polite line.

**Hint 2 (in words).** Try to return what `check_eligibility(a)` gives. If that raises `InvalidApplicantError`, return the words "Cannot process: " followed by the error. If it raises `LoanRejectedError`, return "Rejected: " followed by the error.

**Hint 3 (nearly code).**

```python
try:
    return ...
except InvalidApplicantError as e:
    return f"Cannot process: {e}"
except ...
```

## Build 4 · summarise

**Hint 1 (the idea).** Keep three counters in a dict. Send each customer to the clerk. Which counter goes up depends on what happened: no refusal, a wrong form, or a declined loan.

**Hint 2 (in words).** Start with `{"approved": 0, "rejected": 0, "invalid": 0}`. Loop over the applicants. Inside the loop use try: call `check_eligibility(a)` and add 1 to approved on the next line. Add one `except` for each kind of refusal, each adding 1 to its own counter. Return the dict after the loop.

**Hint 3 (nearly code).**

```python
counts = {"approved": 0, "rejected": 0, "invalid": 0}
for a in applicants:
    try:
        check_eligibility(a)
        counts["approved"] += 1
    except InvalidApplicantError:
        ...
    except LoanRejectedError:
        ...
return counts
```
