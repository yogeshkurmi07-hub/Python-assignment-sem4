import sqlite3

conn = sqlite3.connect("stuData.db")
cursor = conn.cursor()

try:
    cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Aman", 20))

    # demonstrating rollback
    cursor.execute("INSERT INTO students (id, name, age) VALUES (1, 'Error', 22)")

    conn.commit()

except:
    print("Error occurred, rolling back...")
    conn.rollback()

finally:
    conn.close()