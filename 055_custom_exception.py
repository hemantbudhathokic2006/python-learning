# Question 055: Create and raise a custom exception.

class AgeError(Exception):
    pass

try:
    age = 15
    if age < 18:
        raise AgeError("Age must be 18+")
except AgeError as e:
    print(e)
