# Question 063: Demonstrate multiple inheritance and MRO.

class Father:
    def skill(self):
        print("Farming")

class Mother:
    def art(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skill()
c.art()
print([k.__name__ for k in Child.__mro__])
