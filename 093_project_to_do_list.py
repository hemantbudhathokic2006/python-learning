# Question 093: Build a to-do list.

tasks = []
while True:
    choice = input("1.Add 2.Show 3.Exit: ")
    if choice == "1":
        tasks.append(input("Task: "))
    elif choice == "2":
        for i, t in enumerate(tasks, 1):
            print(i, t)
    elif choice == "3":
        break
