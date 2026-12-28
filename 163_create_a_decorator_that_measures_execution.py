# Question 163: Create a decorator that measures execution time.

import time

def timer(func):
    def wrapper(*args):
        start = time.perf_counter()
        result = func(*args)
        print(f"Time: {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timer
def total(n):
    return sum(range(n))

print(total(1000000))
