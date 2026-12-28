# Question 115: Check whether a number is a perfect number.

n = 28
print(sum(i for i in range(1, n) if n % i == 0) == n)
