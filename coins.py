import os 
import requests
url = "https://openapiv1.coinstats.app/coins"
headers =  {"X-API-KEY": os.environ["API_KEY"]}

response = requests.get(url, headers=headers, params= {"limit":5}, timeout=30)
response.raise_for_status()


for coin in response.json()["result"]:
    print(coin["name"], coin["price"])

print(response.status_code)
print(response.url)
print(response.headers.get("content-type"))
print(repr(response.text[:300]))



import sqlite3

conn = sqlite3.connect("coins.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS prices (
        fetched_at TEXT DEFAULT CURRENT_TIMESTAMP,
        name TEXT,
        price REAL
    )
""")

for coin in response.json()["result"]:
    conn.execute(
        "INSERT INTO prices (name, price) VALUES (?, ?)",
        (coin["name"], coin["price"]),
    )

conn.commit()

for row in conn.execute("SELECT * FROM prices"):
    print(row)

conn.close()
