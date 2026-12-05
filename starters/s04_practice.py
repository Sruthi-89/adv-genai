"""Session 4 practice: three short exercises, easy to hard.

Check one at a time, from the adv-genai folder:
    uv run pytest tests/test_s04_practice.py -k easy
    uv run pytest tests/test_s04_practice.py -k medium
    uv run pytest tests/test_s04_practice.py -k hard
"""

from dataclasses import dataclass


# ---- EASY: a function with a default argument ------------------------------

def monthly_interest(principal: float, annual_rate: float = 12.0) -> float:
    """Interest for one month: principal x annual_rate / 12 / 100.

    monthly_interest(100000)        -> 1000.0   (uses the default 12.0)
    monthly_interest(100000, 9.0)   -> 750.0
    """
    pass   # YOU: replace this line


# ---- MEDIUM: raise your own exception --------------------------------------

class InvalidAmountError(Exception):
    """The text is not a usable amount of money."""


def parse_amount(text: str) -> float:
    """Turn text typed by a customer into a number.

    parse_amount("25,000")   -> 25000.0     (remove the commas, then convert)
    parse_amount("abc")      -> raises InvalidAmountError
    parse_amount("-500")     -> raises InvalidAmountError (must not be negative)
    """
    pass   # YOU: replace this line


# ---- HARD: a dataclass, a refusal, and a queue -----------------------------

class InsufficientFundsError(Exception):
    """A withdrawal is larger than the balance."""


@dataclass
class Transaction:
    kind: str        # "deposit" or "withdraw"
    amount: float


def apply(balance: float, t: Transaction) -> float:
    """Return the new balance after one transaction.

    A deposit adds the amount. A withdrawal subtracts it, but raises
    InsufficientFundsError when the amount is more than the balance.
    """
    pass   # YOU: replace this line


def process(balance: float, transactions: list[Transaction]) -> tuple[float, int]:
    """Apply every transaction in order. Skip the ones that are refused.

    Returns (final balance, number of refused transactions). Never raises.
    """
    pass   # YOU: replace this line
