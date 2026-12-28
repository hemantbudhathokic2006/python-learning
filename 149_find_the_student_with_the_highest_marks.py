# Question 149: Find the student with the highest marks.

marks = {"Ram": 70, "Sita": 90, "Hari": 60}
print(max(marks, key=marks.get))
