# Question 022: Print patterns using nested loops.

for i in range(1, 6):
    print("*" * i)
for i in range(1, 4):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
