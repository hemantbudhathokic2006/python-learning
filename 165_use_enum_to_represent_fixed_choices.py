# Question 165: Use Enum to represent fixed choices.

from enum import Enum, auto

class Color(Enum):
    RED = auto()
    GREEN = auto()

for c in Color:
    print(c.name, c.value)
