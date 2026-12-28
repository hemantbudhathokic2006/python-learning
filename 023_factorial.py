# Question 023: Find the factorial of a number using a loop.

n = int(input("Number: "))
fact = 1
for i in range(2, n + 1):
    fact *= i
print("Factorial =", fact)
