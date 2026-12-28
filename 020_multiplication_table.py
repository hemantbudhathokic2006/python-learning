# Question 020: Print the multiplication table of a given number.

n = int(input("Number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
