# Question 150: Sort a list using selection sort.

a = [29, 10, 14, 37, 13]
for i in range(len(a)):
    m = min(range(i, len(a)), key=a.__getitem__)
    a[i], a[m] = a[m], a[i]
print(a)
