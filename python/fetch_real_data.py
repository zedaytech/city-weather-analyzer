"""
Download REAL daily weather for our 4 cities from Open-Meteo (free, no API key)
-----------------------------------------------------------------------------
Source : Open-Meteo Historical Weather API  https://open-meteo.com/
Data   : daily maximum temperature (the "daily high", in C) and
         daily mean relative humidity (%), local time Asia/Karachi.

What this script does:
  1. Downloads the data for every city in CITIES.
  2. Saves it to data/real_weather.csv (a record of the raw data).
  3. Rewrites the sample-data INSERT block inside database/schema.sql,
     so running schema.sql loads the real readings into MySQL.

Run:  python fetch_real_data.py
Then: python setup_database.py   (reloads MySQL with the new data)
"""

import csv
import json
import os
import urllib.parse
import urllib.request

START_DATE = "2026-06-01"
END_DATE = "2026-06-30"

# Same order and ids as the Cities table: (city_id, name, latitude, longitude)
CITIES = [
    (1, "Karachi",   24.8607, 67.0011),
    (2, "Lahore",    31.5204, 74.3587),
    (3, "Islamabad", 33.6844, 73.0479),
    (4, "Hyderabad", 25.3960, 68.3578),
]

API = "https://archive-api.open-meteo.com/v1/archive"
HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "real_weather.csv")
SCHEMA_PATH = os.path.join(HERE, "..", "database", "schema.sql")
BEGIN = "-- BEGIN WEATHER DATA"
END = "-- END WEATHER DATA"


def fetch_city(lat, lon):
    """Return a list of (date, temp_max, humidity) for one location."""
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "start_date": START_DATE,
        "end_date": END_DATE,
        "daily": "temperature_2m_max,relative_humidity_2m_mean",
        "timezone": "Asia/Karachi",
    })
    with urllib.request.urlopen(f"{API}?{params}", timeout=30) as resp:
        daily = json.load(resp)["daily"]
    return list(zip(daily["time"],
                    daily["temperature_2m_max"],
                    daily["relative_humidity_2m_mean"]))


def main():
    rows = []  # (city_id, city_name, date, temp, humidity)
    for city_id, name, lat, lon in CITIES:
        readings = fetch_city(lat, lon)
        for date, temp, hum in readings:
            if temp is None or hum is None:  # skip days with missing data
                continue
            rows.append((city_id, name, date, round(temp, 1), int(round(hum))))
        print(f"{name:<10} {len(readings)} days downloaded")

    # 1) Save raw data as CSV
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["city_id", "city_name", "record_date", "temperature", "humidity"])
        writer.writerows(rows)
    print(f"Saved {len(rows)} rows to {os.path.normpath(CSV_PATH)}")

    # 2) Rewrite the INSERT block in schema.sql
    lines = [
        BEGIN,
        f"-- Real data from Open-Meteo Historical Weather API, {START_DATE} to {END_DATE}",
        "-- temperature = daily maximum (C), humidity = daily mean relative humidity (%)",
        "INSERT INTO Daily_Weather (city_id, record_date, temperature, humidity) VALUES",
    ]
    values = [f"({cid}, '{date}', {temp}, {hum})" for cid, _, date, temp, hum in rows]
    lines.append(",\n".join(values) + ";")
    lines.append(END)
    block = "\n".join(lines)

    with open(SCHEMA_PATH, encoding="utf-8") as f:
        sql = f.read()
    start, end = sql.index(BEGIN), sql.index(END) + len(END)
    with open(SCHEMA_PATH, "w", encoding="utf-8") as f:
        f.write(sql[:start] + block + sql[end:])
    print(f"Updated {os.path.normpath(SCHEMA_PATH)}")


if __name__ == "__main__":
    main()
