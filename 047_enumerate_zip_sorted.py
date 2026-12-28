# Question 047: Use enumerate, zip and sorted.

names = ["Ram", "Sita", "Hari"]
marks = [70, 90, 60]
for i, n in enumerate(names, 1):
    print(i, n)
pairs = sorted(zip(names, marks), key=lambda p: p[1], reverse=True)
print(pairs)
