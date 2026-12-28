# Question 077: Search for an item using linear search.

def linear_search(items, target):
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1

print(linear_search([5, 8, 2, 9], 2))
