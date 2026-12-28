# Question 114: Check whether a number is an Armstrong number.

n = 153
s = str(n)
print(sum(int(d) ** len(s) for d in s) == n)
