# Question 145: Sort a dictionary by its values.

marks = {"Ram": 70, "Sita": 90, "Hari": 60}
print(dict(sorted(marks.items(), key=lambda p: p[1])))
