# Question 062: Demonstrate inheritance using super().

class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

t = Teacher("Sita", "DBMS")
print(t.name, t.subject)
