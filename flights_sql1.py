from sqlalchemy import create_engine, text

# Create an engine that connects to a SQLite database
# file named "example.sqlite3"
engine = create_engine('sqlite:///example.sqlite3')


SELECT
    ID AS id,
    ORIGIN_AIRPORT AS origin,
    DESTINATION_AIRPORT AS destination,
    DEPARTURE_DELAY AS delay
FROM flights
WHERE DEPARTURE_DELAY > 1440;