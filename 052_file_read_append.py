# Question 052: Append to a file and read it line by line.

with open("data.txt", "w") as f:
    f.write("Line 1\n")
with open("data.txt", "a") as f:
    f.write("Line 2\n")
with open("data.txt") as f:
    for line in f:
        print(line.strip())
