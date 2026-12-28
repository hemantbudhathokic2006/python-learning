# Question 050: Define a function and use the __name__ check.

def area(r):
    return 3.14159 * r * r

# Runs only when this file is executed directly
if __name__ == "__main__":
    print(area(5))
