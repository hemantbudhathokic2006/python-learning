# Question 067: Create a data class for a book.

from dataclasses import dataclass

@dataclass
class Book:
    title: str
    price: float = 0.0

print(Book("Python Basics", 450))
