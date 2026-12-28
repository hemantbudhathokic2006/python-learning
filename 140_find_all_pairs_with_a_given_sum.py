# Question 140: Find all pairs with a given sum.

a, target, seen = [2, 7, 4, 5, 3, 6], 9, set()
for x in a:
    if target - x in seen:
        print(target - x, x)
    seen.add(x)
