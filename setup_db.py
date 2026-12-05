import sqlite3

# Creates a local database file 'expenses.db' in your project folder
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL
    )
""")

conn.commit()
conn.close()
print("Database and table created successfully!")