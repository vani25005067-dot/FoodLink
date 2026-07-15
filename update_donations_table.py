import sqlite3

conn = sqlite3.connect("foodlink.db")
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE donations ADD COLUMN status TEXT DEFAULT 'Available'")
    print("Status column added successfully!")
except sqlite3.OperationalError as e:
    print(e)

conn.commit()
conn.close()