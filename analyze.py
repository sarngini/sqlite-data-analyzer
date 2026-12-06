import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

print("--- Total Spend by Category ---")
cursor.execute("""
    SELECT category, COUNT(*) AS items, ROUND(SUM(amount), 2) AS total_spent
    FROM transactions
    GROUP BY category
    ORDER BY total_spent DESC
""")
for row in cursor.fetchall():
    print(f"{row[0]}: {row[1]} items | ${row[2]}")

print("\n--- Top 3 Most Expensive Purchases ---")
cursor.execute("""
    SELECT item, category, amount
    FROM transactions
    ORDER BY amount DESC
    LIMIT 3
""")
for row in cursor.fetchall():
    print(f"{row[0]} ({row[1]}): ${row[2]}")

conn.close()