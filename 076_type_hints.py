# Question 076: Write a function with type hints to find an average.

def average(nums: list[float]) -> float:
    return sum(nums) / len(nums) if nums else 0.0

print(average([10, 20, 30]))
