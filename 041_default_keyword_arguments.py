# Question 041: Demonstrate default and keyword arguments.

def intro(name, course="BITM"):
    print(name, "-", course)

intro("Hemant")
intro(course="BCA", name="Ram")
