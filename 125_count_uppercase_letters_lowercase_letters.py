# Question 125: Count uppercase letters, lowercase letters and digits in a string.

s = "Python3 Is Fun 2026"
print(sum(c.isupper() for c in s), sum(c.islower() for c in s), sum(c.isdigit() for c in s))
