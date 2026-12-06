import csv
import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Clear old rows if re-running the script so data doesn't duplicate
cursor.execute("DELETE FROM transactions")

with open("transactions.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT INTO transactions (item, category, amount) VALUES (?, ?, ?)",
            (row["item"], row["category"], float(row["amount"]))
        )

conn.commit()
print("Successfully loaded CSV rows into expenses.db!")
conn.close()