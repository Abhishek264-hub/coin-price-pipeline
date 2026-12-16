import sqlite3

conn = sqlite3.connect("coins.db")

query = """
    SELECT name, fetched_at, price,
           price - LAG(price) OVER (PARTITION BY name ORDER BY fetched_at) AS change
    FROM prices
    ORDER BY name, fetched_at
"""

for row in conn.execute(query):
    print(row)

conn.close()
