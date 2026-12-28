# Question 121: Print the first five rows of Pascal's triangle.

import math
for n in range(5):
    print([math.comb(n, k) for k in range(n + 1)])
