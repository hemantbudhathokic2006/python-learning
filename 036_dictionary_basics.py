# Question 036: Create a dictionary and loop through its keys and values.

student = {"name": "Hemant", "course": "BITM"}
student["semester"] = 3
print(student["name"])
print(student.get("age", "Not given"))
for key, value in student.items():
    print(key, ":", value)
