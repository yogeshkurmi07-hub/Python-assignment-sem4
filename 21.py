import sqlite3

# Connect to database
conn = sqlite3.connect("stuData.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
""")

# Save changes
conn.commit()

print("Table created successfully!")

# Close connection
conn.close()
