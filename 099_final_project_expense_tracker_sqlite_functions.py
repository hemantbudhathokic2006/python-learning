# Question 099: Build an expense tracker using SQLite.

import sqlite3

con = sqlite3.connect("expense.db")
con.execute("CREATE TABLE IF NOT EXISTS expense (category TEXT, amount REAL)")

def add_expense():
    category = input("Category: ")
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount")
        return
    con.execute("INSERT INTO expense VALUES (?, ?)", (category, amount))
    con.commit()

def report():
    query = "SELECT category, SUM(amount) FROM expense GROUP BY category"
    for category, total in con.execute(query):
        print(f"{category}: Rs. {total:.2f}")

while True:
    choice = input("1.Add 2.Report 3.Exit: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        report()
    elif choice == "3":
        break
con.close()
