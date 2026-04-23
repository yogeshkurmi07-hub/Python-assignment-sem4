import sqlite3

conn = sqlite3.connect("stuData.db")
cursor = conn.cursor()

# INSERT
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Yogesh Kurmi", 18))

# UPDATE
cursor.execute("UPDATE students SET age = ? WHERE name = ?", (19, "Yogesh Kurmi"))

# SELECT
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("Records:")
for row in rows:
    print(row)

# DELETE
cursor.execute("DELETE FROM students WHERE name = ?", ("Chandan",))

conn.commit()
conn.close()

'''
---Output---
Records:
(2, 'Yogesh Kurmi', 19)

'''