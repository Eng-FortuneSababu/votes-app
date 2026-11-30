import sqlite3

conn = sqlite3.connect("votes.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id    INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT NOT NULL,
        votes INTEGER NOT NULL DEFAULT 0
    )
""")

cursor.execute("SELECT COUNT(*) FROM items")
if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO items (name) VALUES (?)",
        [("Dark mode",), ("Offline notes",), ("Faster search",)],
    )

conn.commit()

for row in cursor.execute("SELECT * FROM items"):
    print(row)

conn.close()