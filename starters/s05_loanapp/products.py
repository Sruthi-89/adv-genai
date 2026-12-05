"""Loan products as classes: one base class, two kinds of loan built on it."""


class LoanProduct:
    """Any loan the bank sells: a name, a yearly rate and a longest tenure."""

    def __init__(self, name: str, annual_rate: float, max_tenure_months: int):
        pass   # YOU: replace this line

    def emi(self, principal: float, months: int) -> float:
        """Monthly instalment for this product, rounded to 2 decimals."""
        pass   # YOU: replace this line

    def processing_fee(self, principal: float) -> float:
        """One-time fee. The default is 1% of the amount borrowed."""
        pass   # YOU: replace this line

    def describe(self) -> str:
        """One line for a customer. Written for you: read it, don't change it."""
        return f"{self.name} at {self.annual_rate}% for up to {self.max_tenure_months} months"


class HomeLoan(LoanProduct):
    """A LoanProduct with its own defaults and a capped fee."""

    def __init__(self, annual_rate: float = 8.5, max_tenure_months: int = 360):
        pass   # YOU: replace this line

    def processing_fee(self, principal: float) -> float:
        """0.5% of the amount, but never more than 10,000."""
        pass   # YOU: replace this line


class PersonalLoan(LoanProduct):
    """A LoanProduct with its own defaults and a higher fee."""

    def __init__(self, annual_rate: float = 13.0, max_tenure_months: int = 60):
        pass   # YOU: replace this line

    def processing_fee(self, principal: float) -> float:
        """2% of the amount."""
        pass   # YOU: replace this line


PRODUCTS = {"home": HomeLoan, "personal": PersonalLoan}


def total_emi(*emis: float) -> float:
    """Add up any number of EMIs: total_emi(8997.26, 2275.31, 1500)."""
    pass   # YOU: replace this line


def make_product(kind: str, **kwargs) -> LoanProduct:
    """Build a product by name, passing any extra settings straight through.

    make_product("home")                      -> HomeLoan()
    make_product("home", annual_rate=9.0)     -> HomeLoan(annual_rate=9.0)
    """
    pass   # YOU: replace this line
