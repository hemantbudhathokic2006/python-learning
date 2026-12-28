# Question 024: Check whether a number is prime.

n = int(input("Number: "))
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        print("Not prime")
        break
else:
    print("Prime" if n > 1 else "Not prime")
