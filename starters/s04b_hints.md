# Session 4b hints · BankAccount

Read one hint, close this file, and try again. Open the next hint only if you are still stuck after two minutes.

Keep `mywork\college.py` open beside `bank.py`. Every build has a twin in the Student class you typed in class.

## Build 1 · `__init__`

**Hint 1 (the idea).** Twin: `Student.__init__`. Whatever comes in through the brackets must be written onto the new object, or it is forgotten the moment `__init__` ends.

**Hint 2 (in words).** Store the incoming `owner` on `self.owner`, and the incoming `balance` on `self.balance`.

**Hint 3 (nearly code).** `self.owner = owner` is the first line. The second has the same shape.

## Build 2 · `deposit`

**Hint 1 (the idea).** Twin: `Student.add_mark`. Change THIS object's data through `self`, then hand the answer back with `return`, not `print`.

**Hint 2 (in words).** First the guard: if the amount is zero or less, raise a `ValueError` with the message from the docstring. Otherwise add the amount to `self.balance` and return `self.balance`.

**Hint 3 (nearly code).**

```python
if amount <= 0:
    raise ValueError("Deposit must be more than zero")
self.balance = self.balance + ...
return ...
```

## Build 3 · `withdraw`

**Hint 1 (the idea).** A clerk checks before touching the money. Both checks come first; the balance changes only on the last two lines.

**Hint 2 (in words).** Check one: amount zero or less → raise. Check two: amount more than `self.balance` → raise `ValueError("Insufficient funds")`. Then subtract and return the new balance.

**Hint 3 (nearly code).** The order is: `if amount <= 0: raise ...`, `if amount > self.balance: raise ...`, `self.balance = self.balance - amount`, `return self.balance`.

## Build 4 · `statement`

**Hint 1 (the idea).** Twin: `Student.report`. One f-string, returned.

**Hint 2 (in words).** The owner, a colon, the word balance, then the balance with two decimals. `:.2f` inside the braces gives two decimals.

**Hint 3 (nearly code).** `return f"{self.owner}: balance {self.balance:.2f}"` — type it, don't paste it.

## The second Build 4 test fails: "each object keeps its own balance"

You wrote `balance` somewhere without `self.` in front, or you used a variable outside the class. Every read and every change of the balance must go through `self.balance`.

## `TypeError: ... takes 1 positional argument but 2 were given`

You forgot `self` as the first parameter in a `def` line. Every method's first parameter is `self`.
