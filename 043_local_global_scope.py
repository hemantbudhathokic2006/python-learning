# Question 043: Modify a global variable inside a function.

count = 0

def increase():
    global count
    count += 1

increase()
increase()
print(count)
