"""
City Weather & Temperature Analyzer - Python + MySQL
----------------------------------------------------
This program connects to the MySQL database `weather_analyzer` and lets you:
  1. Insert a new daily temperature / humidity reading
  2. View a weather summary (MAX, MIN, AVG) for every city
  3. View all readings for one city

Install the driver first:   pip install mysql-connector-python
"""

import mysql.connector
from mysql.connector import Error

from db_config import DB_CONFIG


def get_connection():
    """Open and return a connection to the MySQL database."""
    return mysql.connector.connect(**DB_CONFIG)


def list_cities(cursor):
    """Print all cities so the user can pick one."""
    cursor.execute("SELECT city_id, city_name FROM Cities ORDER BY city_id")
    cities = cursor.fetchall()
    print("\nAvailable cities:")
    for city_id, name in cities:
        print(f"  {city_id}. {name}")
    return {row[0] for row in cities}


def insert_reading(conn):
    """Ask the user for a new reading and INSERT it into Daily_Weather."""
    cursor = conn.cursor()
    valid_ids = list_cities(cursor)

    try:
        city_id = int(input("Enter city id: "))
        if city_id not in valid_ids:
            print("Invalid city id.")
            return
        date = input("Enter date (YYYY-MM-DD): ").strip()
        temperature = float(input("Enter temperature (C): "))
        humidity = int(input("Enter humidity (%): "))
    except ValueError:
        print("Please enter numbers for id, temperature and humidity.")
        return

    # %s placeholders keep the query safe from SQL injection
    sql = """INSERT INTO Daily_Weather (city_id, record_date, temperature, humidity)
             VALUES (%s, %s, %s, %s)"""
    try:
        cursor.execute(sql, (city_id, date, temperature, humidity))
        conn.commit()  # save the change permanently
        print(f"Reading saved (row id {cursor.lastrowid}).")
    except Error as e:
        conn.rollback()
        print("Could not insert reading:", e)
    finally:
        cursor.close()


def city_summary(conn):
    """Run the MAX / MIN / AVG aggregate query and print a table."""
    cursor = conn.cursor()
    sql = """
        SELECT c.city_name,
               MAX(w.temperature),
               MIN(w.temperature),
               ROUND(AVG(w.temperature), 1),
               ROUND(AVG(w.humidity), 0),
               COUNT(*)
        FROM Cities c
        JOIN Daily_Weather w ON c.city_id = w.city_id
        GROUP BY c.city_name
        ORDER BY AVG(w.temperature) DESC
    """
    cursor.execute(sql)
    rows = cursor.fetchall()
    cursor.close()

    print("\n{:<12}{:>8}{:>8}{:>8}{:>10}{:>8}".format(
        "City", "Max", "Min", "Avg", "Humidity", "Days"))
    print("-" * 54)
    for name, mx, mn, avg, hum, days in rows:
        print(f"{name:<12}{mx:>8}{mn:>8}{avg:>8}{int(hum):>9}%{days:>8}")


def city_readings(conn):
    """Show every reading for one city, newest first."""
    cursor = conn.cursor()
    valid_ids = list_cities(cursor)
    try:
        city_id = int(input("Enter city id: "))
    except ValueError:
        print("Please enter a number.")
        return
    if city_id not in valid_ids:
        print("Invalid city id.")
        return

    cursor.execute("""SELECT record_date, temperature, humidity
                      FROM Daily_Weather WHERE city_id = %s
                      ORDER BY record_date DESC""", (city_id,))
    print("\nDate          Temp(C)  Humidity")
    for date, temp, hum in cursor.fetchall():
        print(f"{date}    {temp:>6}  {hum:>6}%")
    cursor.close()


def main():
    try:
        conn = get_connection()
    except Error as e:
        print("Could not connect to MySQL:", e)
        print("Check that MySQL is running and the password in db_config.py is correct.")
        return

    print("Connected to MySQL database 'weather_analyzer'.")
    while True:
        print("\n===== City Weather & Temperature Analyzer =====")
        print("1. Insert new daily reading")
        print("2. Show city weather summary (MAX / MIN / AVG)")
        print("3. Show all readings for a city")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            insert_reading(conn)
        elif choice == "2":
            city_summary(conn)
        elif choice == "3":
            city_readings(conn)
        elif choice == "4":
            break
        else:
            print("Invalid choice, try again.")

    conn.close()
    print("Connection closed. Goodbye!")


if __name__ == "__main__":
    main()
