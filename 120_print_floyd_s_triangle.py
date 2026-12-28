# Question 120: Print Floyd's triangle.

n = 1
for i in range(1, 6):
    for _ in range(i):
        print(n, end=" ")
        n += 1
    print()
