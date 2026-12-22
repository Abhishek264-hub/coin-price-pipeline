# Coin Price Pipeline

A small ETL pipeline in Python that fetches cryptocurrency prices from the CoinStats API, stores them in SQLite and tracks price changes over time using SQL.

## How it works

1. **Extract:** pulls current coin prices from the CoinStats API
2. **Transform:** keeps the fields needed (coin name, symbol, price, timestamp)
3. **Load:** inserts each run into a SQLite database
4. **Analyse:** SQL queries compare prices between runs to show changes

## Tech stack

Python, SQLite, SQL, REST APIs, Linux

## Setup

```bash
git clone https://github.com/Abhishek264-hub/coin-price-pipeline.git
cd coin-price-pipeline
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export COINSTATS_API_KEY="your_key_here"
python coins.py
```

## Example output

```
(paste 3-5 real rows from your database here)
```

## Example SQL

```sql
-- paste your best price-change query here
```

## Possible improvements

- Schedule runs with cron or Airflow
- Add error handling and retries for API failures
- Add logging
