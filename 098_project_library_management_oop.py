# Question 098: Build a library management system using classes.

class Library:
    def __init__(self):
        self.books = {"Python": True, "DBMS": True}

    def issue(self, title):
        if self.books.get(title):
            self.books[title] = False
            print(title, "issued")
        else:
            print(title, "not available")

    def give_back(self, title):
        if title in self.books:
            self.books[title] = True
            print(title, "returned")

lib = Library()
lib.issue("Python")
lib.issue("Python")
lib.give_back("Python")
