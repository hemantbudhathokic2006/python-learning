# Question 179: Calculate an electricity bill using slab rates.

units = 180
bill = min(units, 100) * 8 + max(units - 100, 0) * 10
print("Bill:", bill)
