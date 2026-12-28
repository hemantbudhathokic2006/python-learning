# Question 054: Use else, finally and raise in exception handling.

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Not enough balance")
    return balance - amount

try:
    left = withdraw(1000, 500)
except ValueError as e:
    print(e)
else:
    print("Remaining:", left)
finally:
    print("Transaction finished")
