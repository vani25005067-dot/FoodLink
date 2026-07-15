import sqlite3

conn = sqlite3.connect('foodlink.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS donations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    food_name TEXT,
    quantity TEXT,
    location TEXT,
    status TEXT DEFAULT 'Available'
)
''')

conn.commit()
conn.close()

print("Donation Table Created")