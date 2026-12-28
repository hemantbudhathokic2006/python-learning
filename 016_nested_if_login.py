# Question 016: Check a username and password using nested if.

user = input("Username: ")
password = input("Password: ")
if user == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("User not found")
