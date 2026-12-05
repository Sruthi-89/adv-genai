"""Session 4b practice. Run from the adv-genai folder, one level at a time:

    uv run pytest tests/test_s04b_practice.py -k easy

The tests read YOUR file: mywork/s04b_practice.py
"""
import sys
from pathlib import Path

import pytest

MYWORK = Path(__file__).resolve().parent.parent / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def pr():
    if not (MYWORK / "s04b_practice.py").exists():
        pytest.fail("mywork/s04b_practice.py not found. Copy starters/s04b_practice.py "
                    "to mywork/s04b_practice.py first.")
    import s04b_practice
    return s04b_practice


def test_easy_four_functions(pr):
    assert pr.add(2, 3) == 5
    assert pr.subtract(10, 4) == 6
    assert pr.multiply(6, 7) == 42
    assert pr.divide(9, 2) == pytest.approx(4.5)
    with pytest.raises(ValueError):
        pr.divide(1, 0)


def test_easy_calculate_dispatches(pr):
    assert pr.calculate(6, "*", 7) == 42
    assert pr.calculate(10, "-", 4) == 6
    with pytest.raises(ValueError):
        pr.calculate(1, "%", 2)


def test_medium_employee(pr):
    e = pr.Employee("Kiran", 50000, 5000)
    assert (e.name, e.basic, e.allowance) == ("Kiran", 50000, 5000)
    assert e.monthly_salary() == 55000
    assert e.annual_salary() == 660000
    assert pr.Employee("Asha", 40000).monthly_salary() == 40000, "allowance defaults to 0"


def test_medium_raise_changes_only_this_employee(pr):
    a = pr.Employee("Kiran", 50000)
    b = pr.Employee("Asha", 50000)
    a.give_raise(10)
    assert a.basic == pytest.approx(55000)
    assert b.basic == 50000, "a raise for one employee must not change another"


def test_hard_course_enrolls_until_full(pr):
    c = pr.Course("Python", 2)
    assert c.enrolled == []
    assert c.enroll("Arjun") is True
    assert c.enroll("Arjun") is False, "no duplicates"
    assert c.enroll("Priya") is True
    assert c.enroll("Sana") is False, "the course is full"
    assert c.enrolled == ["Arjun", "Priya"]
    assert c.seats_left() == 0


def test_hard_two_courses_have_separate_lists(pr):
    a = pr.Course("Python", 3)
    b = pr.Course("SQL", 3)
    a.enroll("Arjun")
    assert b.enrolled == [], "each Course object needs its own list, created in __init__"
    assert b.seats_left() == 3
