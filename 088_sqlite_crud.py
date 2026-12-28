# Question 088: Perform insert, update, delete and select in SQLite.

import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE item (name TEXT, price INTEGER)")
con.executemany("INSERT INTO item VALUES (?, ?)", [("Pen", 20), ("Book", 300)])
con.execute("UPDATE item SET price = ? WHERE name = ?", (25, "Pen"))
con.execute("DELETE FROM item WHERE name = ?", ("Book",))
print(con.execute("SELECT * FROM item").fetchall())
con.close()
