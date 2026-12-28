# Question 118: Solve the FizzBuzz problem from 1 to 30.

for i in range(1, 31):
    print("Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or i)
