# Question 075: Generate permutations, combinations and products using itertools.

from itertools import permutations, combinations, product
print(list(permutations("ABC", 2)))
print(list(combinations("ABC", 2)))
print(list(product([0, 1], repeat=2)))
