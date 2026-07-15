import sqlite3

conn = sqlite3.connect('foodlink.db')
cursor = conn.cursor()

cursor.execute("""
ALTER TABLE donations
ADD COLUMN status TEXT DEFAULT 'Available'
""")

conn.commit()
conn.close()

print("Status column added")