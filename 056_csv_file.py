# Question 056: Write and read a CSV file.

import csv
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    w.writerows([["Ram", 80], ["Sita", 92]])
with open("students.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["marks"])
