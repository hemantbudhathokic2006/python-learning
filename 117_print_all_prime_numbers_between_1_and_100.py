# Question 117: Print all prime numbers between 1 and 100.

print([n for n in range(2, 101) if all(n % i for i in range(2, int(n ** 0.5) + 1))])
