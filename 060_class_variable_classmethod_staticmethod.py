# Question 060: Use a class variable, class method and static method.

class Campus:
    name = "Ambikeshwari"
    total = 0

    def __init__(self):
        Campus.total += 1

    @classmethod
    def count(cls):
        return cls.total

    @staticmethod
    def welcome():
        print("Welcome")

Campus()
Campus()
Campus.welcome()
print(Campus.name, Campus.count())
