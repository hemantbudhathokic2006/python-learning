# Question 182: Separate even and odd numbers from a list.

nums = range(1, 11)
print([n for n in nums if n % 2 == 0], [n for n in nums if n % 2])
