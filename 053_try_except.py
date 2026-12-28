# Question 053: Handle invalid input and division by zero.

try:
    n = int(input("Number: "))
    print(100 / n)
except ValueError:
    print("Please enter a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
