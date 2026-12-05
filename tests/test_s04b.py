"""Session 4b checkpoint. Run from the adv-genai folder:

    uv run pytest tests/test_s04b.py -k college     the College code you typed in class
    uv run pytest tests/test_s04b.py -k build1      your BankAccount, one build at a time
    uv run pytest tests/test_s04b.py                everything: 9 passed

The tests read YOUR files: mywork/college.py and mywork/bank.py
"""
import sys
from pathlib import Path

import pytest

MYWORK = Path(__file__).resolve().parent.parent / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def college():
    if not (MYWORK / "college.py").exists():
        pytest.fail("mywork/college.py not found. Create it in class: code mywork\\college.py")
    import college
    return college


@pytest.fixture(scope="module")
def bank():
    if not (MYWORK / "bank.py").exists():
        pytest.fail("mywork/bank.py not found. Copy starters/s04b_bank.py to mywork/bank.py first.")
    import bank
    return bank


# ---- College (typed together in class) --------------------------------------

def test_college_student_stores_its_fields(college):
    s = college.Student("Arjun", 101, [78, 85, 90])
    assert (s.name, s.roll_no, s.marks) == ("Arjun", 101, [78, 85, 90])


def test_college_student_methods(college):
    assert college.Student("Arjun", 101, [78, 85, 90]).grade() == "A"
    assert college.Student("Priya", 102, [55, 62, 70]).grade() == "B"
    assert college.Student("Sana", 103, [35, 42, 38]).grade() == "F"
    assert college.Student("Arjun", 101, [78, 85, 90]).report() == "101 Arjun: average 84.3, grade A"


def test_college_classroom(college):
    room = college.Classroom("CSE-A")
    arjun = college.Student("Arjun", 101, [78, 85, 90])
    priya = college.Student("Priya", 102, [55, 62, 70])
    room.add(arjun)
    room.add(priya)
    assert len(room.students) == 2
    assert room.topper() is arjun
    assert room.class_average() == pytest.approx((84.333 + 62.333) / 2, abs=0.01)


# ---- Your BankAccount: build1 ... build4 -------------------------------------

def test_build1_constructor_stores_owner_and_balance(bank):
    acc = bank.BankAccount("Arjun", 1000)
    assert acc.owner == "Arjun", "store the owner on self.owner"
    assert acc.balance == 1000, "store the opening balance on self.balance"


def test_build1_default_balance_is_zero(bank):
    assert bank.BankAccount("Priya").balance == 0, "the default opening balance is 0.0"


def test_build2_deposit(bank):
    acc = bank.BankAccount("Arjun", 1000)
    assert acc.deposit(500) == 1500, "deposit must RETURN the new balance (return, not print)"
    assert acc.balance == 1500, "deposit must change self.balance"
    with pytest.raises(ValueError):
        acc.deposit(0)
    with pytest.raises(ValueError):
        acc.deposit(-100)
    assert acc.balance == 1500, "a refused deposit must not change the balance"


def test_build3_withdraw(bank):
    acc = bank.BankAccount("Priya", 1000)
    assert acc.withdraw(300) == 700
    assert acc.balance == 700
    with pytest.raises(ValueError, match="Insufficient funds"):
        acc.withdraw(5000)
    with pytest.raises(ValueError):
        acc.withdraw(0)
    assert acc.balance == 700, "a refused withdrawal must not change the balance"
    assert acc.withdraw(700) == 0, "withdrawing the whole balance is allowed"


def test_build4_statement(bank):
    assert bank.BankAccount("Arjun", 1500).statement() == "Arjun: balance 1500.00"
    assert bank.BankAccount("Sana", 99.5).statement() == "Sana: balance 99.50"


def test_build4_two_accounts_keep_their_own_balance(bank):
    a = bank.BankAccount("Arjun", 1000)
    b = bank.BankAccount("Priya", 1000)
    a.deposit(500)
    b.withdraw(300)
    assert (a.balance, b.balance) == (1500, 700), "each object keeps its own balance"
