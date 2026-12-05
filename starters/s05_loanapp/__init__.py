"""loanapp: a small package for loan products and settings.

A folder becomes a package when it holds an __init__.py. The imports below
decide what `from loanapp import ...` offers to the rest of the program.
"""

from .config import ConfigError, Settings, load_settings
# YOU (Build 1): add one line that imports HomeLoan, LoanProduct, PersonalLoan,
# make_product and total_emi from .products
