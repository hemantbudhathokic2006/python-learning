# Question 031: Find the second largest number in a list.

nums = [12, 45, 7, 45, 30]
unique = sorted(set(nums))
print("Second largest =", unique[-2])
