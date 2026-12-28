# Question 095: Build an ATM simulation.

balance = 1000
while True:
    ch = input("1.Balance 2.Deposit 3.Withdraw 4.Exit: ")
    if ch == "1":
        print("Balance:", balance)
    elif ch in ("2", "3"):
        amt = int(input("Amount: "))
        if amt <= 0 or (ch == "3" and amt > balance):
            print("Invalid amount")
        else:
            balance += amt if ch == "2" else -amt
    elif ch == "4":
        break
