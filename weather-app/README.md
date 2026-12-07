# Weather App

A command-line app that shows the current weather for any city. Type a city name and the app finds it, gets the live temperature and wind speed from the internet, and saves every search to a small database so you can look at your history later.

This is my second Python project, built while learning to become an AI engineer.

## Features

- Search for any city by name
- Show the current temperature (°C) and wind speed (km/h)
- Tell you when a city can't be found
- Save every search to a SQLite database (`weather.db`)
- Show your search history, newest first
- Handle network problems: a slow server, no internet, or a server error won't crash the app

## How it works

The app uses two free [Open-Meteo](https://open-meteo.com/) APIs. No API key is needed.

1. The [geocoding API](https://open-meteo.com/en/docs/geocoding-api) turns the city name into a latitude and longitude.
2. The [weather API](https://open-meteo.com/en/docs) uses those two numbers to get the current weather.

## How to run

You need [Python 3](https://www.python.org/downloads/).

```bash
git clone https://github.com/motazh6299/ai-engineering-projects.git
cd ai-engineering-projects/weather-app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python weather_app.py
```

On Windows, create the environment with `py -m venv .venv`, then switch it on with `source .venv/Scripts/activate` (Git Bash) or `.venv\Scripts\Activate.ps1` (PowerShell).

## Example

```text
1. Check weather
2. Show history
3. Quit
Choose: 1
City: London
London, United Kingdom: 7.7 °C, wind 2.9 km/h
2026-12-07T20:30
Saved!
Choose: 1
City: Tokyo
Tokyo, Japan: 10.8 °C, wind 4.8 km/h
2026-12-07T20:30
Saved!
Choose: 1
City: Xyzabc
City not found
Choose: 2
2026-12-07T20:30  Tokyo: 10.8 °C, wind 4.8 km/h
2026-12-07T20:30  London: 7.7 °C, wind 2.9 km/h
Choose: 3
Bye!
```

The time is when the weather was measured, in GMT. Open-Meteo updates it every 15 minutes.

## What I learned

- Calling web APIs with `requests`: query parameters, timeouts, and JSON
- Reading nested data (a dictionary inside a list inside a dictionary)
- Returning `None` when a function finds nothing
- Passing one function's result into the next function
- Saving and reading data with SQLite (`CREATE TABLE`, `INSERT`, `SELECT`, `ORDER BY`)
- Handling network and server errors with `try` / `except` and `raise_for_status()`
- Using a virtual environment and `requirements.txt`
