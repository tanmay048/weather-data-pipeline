import sqlite3
from src.api_client import fetch_weather
from src.validator import validate

CITIES = ["Mumbai", "Delhi", "Bangalore", "Chennai"]

def run_pipeline():
    conn = sqlite3.connect('database/weather.db')
    cursor = conn.cursor()

    for city in CITIES:
        data = fetch_weather(city)

        if validate(data):
            cursor.execute("INSERT OR IGNORE INTO cities (city_name) VALUES (?)", (city,))
            cursor.execute("SELECT city_id FROM cities WHERE city_name=?", (city,))
            city_id = cursor.fetchone()[0]

            cursor.execute('''
                INSERT INTO weather (city_id, temperature, humidity, pressure, wind_speed, condition)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (city_id, data["temp"], data["humidity"], data["pressure"], data["wind"], data["condition"]))

            cursor.execute("INSERT INTO logs (message) VALUES (?)", (f"Inserted {city}",))

            # ✅ LOG FILE
            with open("logs/log.txt", "a") as f:
                f.write(f"Inserted data for {city}\n")

            print(f"✅ Data inserted for {city}")

        else:
            # ✅ LOG INVALID
            with open("logs/log.txt", "a") as f:
                f.write(f"Invalid data for {city}\n")

            print(f"❌ Invalid data for {city}")

    conn.commit()
    conn.close()