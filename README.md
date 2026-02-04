# Flights SQL — Flight Search CLI

A command-line application to search flight data using SQLAlchemy and SQLite.

## Search Modes

1. **By flight ID** — look up a specific flight
2. **By date** — find all flights on a given date (DD/MM/YYYY)
3. **By airline** — list delayed flights for a named airline
4. **By airport** — list delayed departures from an IATA airport code

## Setup

```bash
pip install -r requirements.txt
python main.py
```

Requires a `flights.sqlite3` database file in the `Data/` folder.

## Project Structure

```
flights-sql/
├── main.py          # CLI menu and user input handling
├── flights_data.py  # Data layer — all SQL queries
├── flights_sql1.py  # Earlier version: basic delayed flights query
└── requirements.txt
```

## Key Learnings

- Separating SQL into a data layer keeps the UI code clean
- Parameterized queries with SQLAlchemy prevent SQL injection
- Function dispatch dict maps menu numbers to functions cleanly
- `row._mapping` converts SQLAlchemy rows to dict-like objects for safe key access
