# Question 159: Count the ways to climb n stairs using dynamic programming.

a, b = 1, 1
for _ in range(10):
    a, b = b, a + b
print(a)
