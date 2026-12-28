# Question 162: Create a function with a preset argument using partial.

from functools import partial
square = partial(pow, exp=2)
print(square(9))
