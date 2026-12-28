# Question 097: Build a student result system.

students = {"Ram": [80, 75, 90], "Sita": [95, 88, 92], "Hari": [35, 60, 50]}
for name, marks in students.items():
    per = sum(marks) / len(marks)
    result = "Pass" if min(marks) >= 40 else "Fail"
    print(f"{name}: {per:.2f}% {result}")
