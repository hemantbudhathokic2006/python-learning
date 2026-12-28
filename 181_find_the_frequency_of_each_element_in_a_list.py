# Question 181: Find the frequency of each element in a list.

items = [1, 2, 2, 3, 3, 3]
print({x: items.count(x) for x in set(items)})
