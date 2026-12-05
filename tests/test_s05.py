"""Session 5 checkpoint. Run from the adv-genai folder with:  uv run pytest tests/test_s05.py

The tests read YOUR package: the folder mywork/loanapp
"""
import sys
from pathlib import Path

import pytest

MYWORK = Path(__file__).resolve().parent.parent / "mywork"
sys.path.insert(0, str(MYWORK))


@pytest.fixture(scope="module")
def products():
    if not (MYWORK / "loanapp" / "__init__.py").exists():
        pytest.fail("mywork/loanapp not found. Copy the folder starters/s05_loanapp "
                    "to mywork/loanapp first (README, Session 5, step 2).")
    from loanapp import products
    return products


@pytest.fixture(scope="module")
def config(products):
    from loanapp import config
    return config


def test_package_exports_its_names(products):
    from loanapp import HomeLoan, LoanProduct, PersonalLoan, load_settings, make_product, total_emi  # noqa: F401


def test_product_stores_its_fields(products):
    p = products.LoanProduct("Car loan", 9.5, 84)
    assert (p.name, p.annual_rate, p.max_tenure_months) == ("Car loan", 9.5, 84)
    assert p.describe() == "Car loan at 9.5% for up to 84 months"


def test_emi(products):
    p = products.LoanProduct("Home loan", 9.0, 360)
    assert p.emi(1000000, 240) == pytest.approx(8997.26)


def test_base_processing_fee_is_one_percent(products):
    p = products.LoanProduct("Car loan", 9.5, 84)
    assert p.processing_fee(200000) == pytest.approx(2000)


def test_home_loan_is_a_loan_product_with_a_capped_fee(products):
    home = products.HomeLoan()
    assert isinstance(home, products.LoanProduct)
    assert (home.name, home.annual_rate, home.max_tenure_months) == ("Home loan", 8.5, 360)
    assert home.processing_fee(1000000) == pytest.approx(5000)
    assert home.processing_fee(5000000) == pytest.approx(10000), "the fee is capped at 10,000"


def test_personal_loan_has_its_own_fee(products):
    personal = products.PersonalLoan(annual_rate=12.5)
    assert (personal.name, personal.annual_rate, personal.max_tenure_months) == ("Personal loan", 12.5, 60)
    assert personal.processing_fee(100000) == pytest.approx(2000)


def test_total_emi_takes_any_number_of_values(products):
    assert products.total_emi(1000, 2500.5) == pytest.approx(3500.5)
    assert products.total_emi(1000, 2000, 3000, 4000) == pytest.approx(10000)
    assert products.total_emi() == 0


def test_make_product_passes_settings_through(products):
    home = products.make_product("home", annual_rate=9.0)
    assert isinstance(home, products.HomeLoan)
    assert home.annual_rate == 9.0
    with pytest.raises(ValueError):
        products.make_product("gold")


def test_load_settings_uses_defaults(config):
    s = config.load_settings({})
    assert (s.bank_name, s.min_credit_score, s.max_foir) == ("Demo Bank", 650, 0.5)


def test_load_settings_converts_and_rejects_bad_values(config):
    s = config.load_settings({"MIN_CREDIT_SCORE": "700", "MAX_FOIR": "0.4"})
    assert (s.min_credit_score, s.max_foir) == (700, 0.4)
    with pytest.raises(config.ConfigError):
        config.load_settings({"MIN_CREDIT_SCORE": "seven hundred"})
