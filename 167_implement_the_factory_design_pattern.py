# Question 167: Implement the Factory design pattern.

class Circle:
    def draw(self):
        return "Circle"

class Square:
    def draw(self):
        return "Square"

def factory(kind):
    return {"circle": Circle, "square": Square}[kind]()

print(factory("circle").draw())
