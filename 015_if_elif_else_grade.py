# Question 015: Print the grade of a student based on marks.

marks = int(input("Marks: "))
if marks >= 80:
    print("Distinction")
elif marks >= 60:
    print("First Division")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")
