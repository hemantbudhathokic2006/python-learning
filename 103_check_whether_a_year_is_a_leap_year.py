# Question 103: Check whether a year is a leap year.

y = 2028
print(y % 400 == 0 or (y % 4 == 0 and y % 100 != 0))
