# Question 127: Find the first non-repeating character in a string.

s = "swiss"
print(next((c for c in s if s.count(c) == 1), None))
