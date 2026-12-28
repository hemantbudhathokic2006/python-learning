# Question 141: Split a list into chunks of three.

a = list(range(1, 11))
print([a[i:i + 3] for i in range(0, len(a), 3)])
