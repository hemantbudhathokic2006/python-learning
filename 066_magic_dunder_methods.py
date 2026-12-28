# Question 066: Overload operators using dunder methods.

class Money:
    def __init__(self, rs):
        self.rs = rs

    def __add__(self, other):
        return Money(self.rs + other.rs)

    def __str__(self):
        return f"Rs. {self.rs}"

print(Money(100) + Money(250))
