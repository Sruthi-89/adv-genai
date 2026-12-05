"""Session 4b · Your turn: a bank account, built the same way as Student.

Copy this file to mywork\\bank.py, then fill in every line that says YOU.
Copilot off. Do not rename anything: the tests look for these exact names.

Check one build at a time, from the adv-genai folder:
    uv run pytest tests/test_s04b.py -k build1      (then build2, build3, build4)
Stuck for two minutes? Read ONE hint in starters\\s04b_hints.md.

Student (in class)                  BankAccount (your turn)
------------------                  -----------------------
name, roll_no, marks                owner, balance
add_mark(mark)                      deposit(amount), withdraw(amount)
report()                            statement()
"""


class BankAccount:
    """The blank account-opening form. Every account object is filled in from it."""

    # ---- BUILD 1: the constructor --------------------------------------------
    def __init__(self, owner: str, balance: float = 0.0):
        """Store the owner's name and the opening balance on the new object.

        BankAccount("Arjun", 1000)  -> owner "Arjun", balance 1000
        BankAccount("Priya")        -> owner "Priya", balance 0.0 (the default)
        """
        pass   # YOU: two lines, both start with self.

    # ---- BUILD 2: deposit ----------------------------------------------------
    def deposit(self, amount: float) -> float:
        """Add amount to THIS account's balance and return the new balance.

        If amount is 0 or less, raise ValueError("Deposit must be more than zero")
        and leave the balance unchanged.
        """
        pass   # YOU: replace this line

    # ---- BUILD 3: withdraw ---------------------------------------------------
    def withdraw(self, amount: float) -> float:
        """Take amount out of THIS account's balance and return the new balance.

        If amount is 0 or less, raise ValueError("Withdrawal must be more than zero").
        If amount is more than the balance, raise ValueError("Insufficient funds").
        In both cases the balance must not change.
        Withdrawing the whole balance is allowed (it leaves 0).
        """
        pass   # YOU: replace this line

    # ---- BUILD 4: statement --------------------------------------------------
    def statement(self) -> str:
        """One line for the customer, the balance with exactly 2 decimals.

        BankAccount("Arjun", 1500).statement()  -> "Arjun: balance 1500.00"
        """
        pass   # YOU: one line, an f-string (look at Student.report for the pattern)


# ---- Written for you: read it, run it, don't change it ----------------------
if __name__ == "__main__":
    arjun_acc = BankAccount("Arjun", 1000)
    priya_acc = BankAccount("Priya", 1000)

    arjun_acc.deposit(500)
    priya_acc.withdraw(300)

    print(arjun_acc.statement())     # Arjun: balance 1500.00
    print(priya_acc.statement())     # Priya: balance 700.00

    try:
        priya_acc.withdraw(5000)
    except ValueError as e:
        print(f"Refused: {e}")       # Refused: Insufficient funds
    print(priya_acc.statement())     # Priya: balance 700.00  (unchanged)
