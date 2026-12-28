# Question 072: Create your own context manager.

from contextlib import contextmanager

@contextmanager
def section(title):
    print("Start", title)
    try:
        yield
    finally:
        print("End", title)

with section("demo"):
    print("Working...")
