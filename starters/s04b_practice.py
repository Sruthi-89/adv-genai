"""Session 4b practice (after class): three short exercises, easy to hard.

Copy this file to mywork\\s04b_practice.py, then check one at a time, from the adv-genai folder:
    uv run pytest tests/test_s04b_practice.py -k easy
    uv run pytest tests/test_s04b_practice.py -k medium
    uv run pytest tests/test_s04b_practice.py -k hard
"""


# ---- EASY: a calculator made of functions ------------------------------------

def add(a: float, b: float) -> float:
    pass   # YOU: replace this line


def subtract(a: float, b: float) -> float:
    pass   # YOU: replace this line


def multiply(a: float, b: float) -> float:
    pass   # YOU: replace this line


def divide(a: float, b: float) -> float:
    """a / b. If b is 0, raise ValueError("Cannot divide by zero")."""
    pass   # YOU: replace this line


def calculate(a: float, op: str, b: float) -> float:
    """Call ONE of the four functions above, chosen by op: "+", "-", "*" or "/".

    calculate(6, "*", 7)   -> 42
    Any other op: raise ValueError("Unknown operator").
    """
    pass   # YOU: replace this line


# ---- MEDIUM: an Employee class -----------------------------------------------

class Employee:
    """An employee with a monthly basic pay and a monthly allowance."""

    def __init__(self, name: str, basic: float, allowance: float = 0.0):
        pass   # YOU: store all three on self

    def monthly_salary(self) -> float:
        """basic + allowance"""
        pass   # YOU: replace this line

    def annual_salary(self) -> float:
        """12 x monthly salary. Call monthly_salary() through self; don't repeat the sum."""
        pass   # YOU: replace this line

    def give_raise(self, percent: float) -> None:
        """Increase basic (not allowance) by percent. give_raise(10) on 50000 -> 55000."""
        pass   # YOU: replace this line


# ---- HARD: a Course that holds students, with a seat limit --------------------

class Course:
    """A course with a fixed number of seats. Holds student NAMES (strings)."""

    def __init__(self, title: str, seats: int):
        pass   # YOU: store title and seats; start an EMPTY list self.enrolled

    def enroll(self, student_name: str) -> bool:
        """Add the name and return True.

        Return False (and add nothing) if the course is full
        or the name is already enrolled.
        """
        pass   # YOU: replace this line

    def seats_left(self) -> int:
        pass   # YOU: replace this line
