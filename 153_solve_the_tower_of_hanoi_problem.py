# Question 153: Solve the Tower of Hanoi problem.

def hanoi(n, a, b, c):
    if n:
        hanoi(n - 1, a, c, b)
        print(a, "->", c)
        hanoi(n - 1, b, a, c)

hanoi(3, "A", "B", "C")
