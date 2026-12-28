# Question 087: Create an SQLite table and insert a record.

import sqlite3
con = sqlite3.connect("school.db")
con.execute("CREATE TABLE IF NOT EXISTS student (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
con.execute("INSERT INTO student (name, marks) VALUES (?, ?)", ("Ram", 80))
con.commit()
print(con.execute("SELECT * FROM student").fetchall())
con.close()
