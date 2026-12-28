# Question 042: Demonstrate *args and **kwargs.

def total(*args):
    return sum(args)

def info(**kwargs):
    for k, v in kwargs.items():
        print(k, v)

print(total(1, 2, 3, 4))
info(city="Ghorahi", country="Nepal")
