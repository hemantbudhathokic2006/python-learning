# Question 069: Generate even numbers using a generator.

def even_numbers(limit):
    for i in range(0, limit + 1, 2):
        yield i

for n in even_numbers(10):
    print(n)
total = sum(x * x for x in range(100))
print(total)
