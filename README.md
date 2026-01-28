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
