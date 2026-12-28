# Question 051: Write text to a file.

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Python file handling\n")
    f.write("Second line\n")
print("Saved")
