# Question 059: Use a constructor and a method in a class.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(self.name, self.marks)

Student("Ram", 85).show()
