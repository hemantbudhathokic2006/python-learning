# Question 071: Create a multiplier function using a closure.

def multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = multiplier(2)
print(double(8))
