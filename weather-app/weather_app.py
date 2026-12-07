import requests
import sqlite3


print("1. Check weather")
print("2. Show history")
print("3. Quit")

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

conn = sqlite3.connect("weather.db")
conn.execute(
    "CREATE TABLE IF NOT EXISTS searches (city TEXT, temperature REAL, wind REAL, time TEXT)"
)


def find_city(name):
    params = {"name": name, "count": 1}
    response = requests.get(GEO_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    if "results" not in data:
        return None
    return data["results"][0]


def get_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    # print(data)
    return data["current"]


def save_search(city, temperature, wind, time):
    conn.execute(
        "INSERT INTO searches VALUES (?, ?, ?, ?)", (city, temperature, wind, time)
    )
    conn.commit()
    print("Saved!")


def show_history():
    query = "SELECT city, temperature, wind, time FROM searches ORDER BY rowid DESC"
    for row in conn.execute(query):
        print(f"{row[3]}  {row[0]}: {row[1]} °C, wind {row[2]} km/h")


while True:
    choose = input("Choose: ")

    if choose == "1":
        try:
            city = input("City: ")
            city_found = find_city(city)
            # print(city_found)
            if city_found is None:
                print("City not found")
            else:
                city_weather = get_weather(
                    city_found["latitude"], city_found["longitude"]
                )
                print(
                    f"{city_found['name']}, {city_found['country']}: {city_weather['temperature_2m']} °C, wind {city_weather['wind_speed_10m']} km/h"
                )
                print(city_weather["time"])
                save_search(
                    city_found["name"],
                    city_weather["temperature_2m"],
                    city_weather["wind_speed_10m"],
                    city_weather["time"],
                )
        except requests.exceptions.RequestException:
            print("Network problem. Check your internet and try again.")

    elif choose == "2":
        show_history()
    elif choose == "3":
        print("Bye!")
        break
    else:
        print("Invalid Choice.")

conn.close()

# city:
# {'id': 2643743, 'name': 'London', 'latitude': 51.50853, 'longitude': -0.12574, 'elevation': 25.0, 'feature_code': 'PPLC', 'country_code': 'GB', 'admin1_id': 6269131, 'admin2_id': 2648110, 'timezone': 'Europe/London', 'population': 8961989, 'country_id': 2635167, 'country': 'United Kingdom', 'admin1': 'England', 'admin2': 'Greater London'}

#city_weather
# {'latitude': 51.51147, 'longitude': -0.13078308, 'generationtime_ms': 0.034809112548828125, 'utc_offset_seconds': 0, 'timezone': 'GMT', 'timezone_abbreviation': 'GMT', 'elevation': 23.0, 'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C', 'wind_speed_10m': 'km/h'}, 'current': {'time': '2026-12-06T23:45', 'interval': 900, 'temperature_2m': 9.0, 'wind_speed_10m': 5.0}}
