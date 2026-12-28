# Question 032: Create lists of squares and even numbers using list comprehension.

squares = [x ** 2 for x in range(1, 11)]
evens = [x for x in range(20) if x % 2 == 0]
print(squares)
print(evens)
