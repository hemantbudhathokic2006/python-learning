# Question 061: Demonstrate encapsulation using a property.

class Account:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

a = Account(500)
a.deposit(200)
print(a.balance)
