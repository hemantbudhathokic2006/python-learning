# Question 152: Sort a list using quick sort.

def quick(a):
    if len(a) <= 1:
        return a
    p, rest = a[0], a[1:]
    return quick([x for x in rest if x < p]) + [p] + quick([x for x in rest if x >= p])

print(quick([10, 7, 8, 9, 1, 5]))
