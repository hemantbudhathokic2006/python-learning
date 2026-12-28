# Question 092: Build a number guessing game.

import random
secret = random.randint(1, 100)
for attempt in range(1, 8):
    guess = int(input("Guess (1-100): "))
    if guess == secret:
        print("Correct! Attempts:", attempt)
        break
    print("Too low" if guess < secret else "Too high")
else:
    print("Game over. Number was", secret)
