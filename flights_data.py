from sqlalchemy import create_engine, text

# Define the database URL
DATABASE_URL = "sqlite:///../Data/flights.sqlite3"

engine = create_engine(DATABASE_URL)

QUERY_DELAYED_FLIGHTS_BY_AIRLINE = """
SELECT flights.*, airlines.airline AS AIRLINE, flights.ID as FLIGHT_ID,
       flights.DEPARTURE_DELAY as DELAY
FROM flights
JOIN airlines ON flights.airline = airlines.id
WHERE airlines.airline LIKE :airline_name
  AND flights.DEPARTURE_DELAY > 0
"""

def execute_query(query, params):
    """
    Execute an SQL query with the params provided in a dictionary,
    and returns a list of records (dictionary-like objects).
    If an exception was raised, print the error, and return an empty list.
    """
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query), params)   #query with bound params
            return list(result)
    except Exception as e:
        print("Query error:", e)
        return []


def get_flight_by_id(flight_id):
    """
    Searches for flight details using flight ID.
    If the flight was found, returns a list with a single record.
    """

    query = """
    SELECT flights.*, airlines.airline AS AIRLINE, flights.ID as FLIGHT_ID,
           flights.DEPARTURE_DELAY as DELAY
    FROM flights
    JOIN airlines ON flights.airline = airlines.id
    WHERE flights.ID = :id
    """
    return execute_query(query, {"id": flight_id})



def flights_by_date(day, month, year):

    """return all flights within given date from the departure_time field."""

    day_str = f"{int(day):02d}"
    month_str = f"{int(month):02d}"
    year_str = str(year)

    query = """
    SELECT flights.*, airlines.airline AS AIRLINE, FLIGHTS.ID AS FLIGHT_ID, flights.DEPARTURE_DELAY as DELAY
    FROM flights
    JOIN airlines ON flights.airline = airlines.id
    WHERE strftime('%d', departure_time) = :day
        AND strftime('%m', departure_time) = :month
        AND strftime('%Y', departure_time) = :year
"""
    param ={"day": day_str, "month": month_str, "year": year_str}
    return execute_query(query, param)

def delayed_flights_by_airline(airline_name):
    """ Returns delayed flights filtered by airline name"""

    param = {"airline_name": f"%{airline_name}%"}
    return execute_query(QUERY_DELAYED_FLIGHTS_BY_AIRLINE, param)


def delayed_flights_by_airport(airport_code):
    """ get all delayed flights from a given origin airport (IATA CODE)"""

    query = """
    SELECT flights.*, airlines.airline AS AIRLINE, flights.ID AS FLIGHT_ID,
        flights.DEPARTURE_DELAY as DELAY
    FROM flights
    JOIN airlines ON flights.airline = airlines.id
    WHERE airlines.airline =: airline
        AND flights.DEPARTURE_DELAY IS NOT NULL
        AND flights.DEPARTURE_DELAY > 0 
    """
    return execute_query(query, {"airport": airport_code})



