# Dev Notes

## Data Layer Pattern
- `flights_data.py` contains all SQL queries as module-level functions
- `execute_query(query, params)` is a reusable wrapper — handles exceptions and returns a clean list
- `main.py` never writes SQL directly — it calls data functions only

## Parameterized Queries
- SQL params are passed as a dict: `{"id": flight_id}`
- SQLAlchemy binds them safely — prevents SQL injection
- `:param_name` syntax in the SQL string matches dict keys
