# Question 178: Build a simple bank management system.

class Bank:
    def __init__(self):
        self.accounts = {}

    def open(self, name, amount):
        self.accounts[name] = amount

    def transfer(self, a, b, amount):
        if 0 < amount <= self.accounts[a]:
            self.accounts[a] -= amount
            self.accounts[b] += amount
            return True
        return False

bank = Bank()
bank.open("Ram", 1000)
bank.open("Sita", 500)
print(bank.transfer("Ram", "Sita", 300), bank.accounts)
