# 🌤️ Weather CLI

A lightweight command-line tool that shows current weather for any city in the world — **no API key required**.

Built with Python's standard library using the free [Open-Meteo API](https://open-meteo.com/).

---

## Features

- 🌍 Works for any city worldwide
- 🔑 No API key or account needed
- 📦 Zero external dependencies (pure standard library)
- ⚡ Fast single-command lookup

---

## Usage

```bash
python weather.py London
python weather.py "New York"
python weather.py Tokyo
```

**Example output:**
```
========================================
  Weather in London
========================================
  Condition   : Partly cloudy
  Temperature : 14.2°C
  Humidity    : 72%
  Wind Speed  : 18.5 km/h
========================================
```

---

## Installation

```bash
git clone https://github.com/yourusername/weather-cli.git
cd weather-cli
python weather.py <city>
```

No `pip install` needed!

---

## How It Works

1. Geocodes the city name using the Open-Meteo geocoding API
2. Fetches real-time weather data by coordinates
3. Maps WMO weather codes to human-readable descriptions

---

## Tech Stack

- **Language:** Python 3.8+
- **APIs:** [Open-Meteo](https://open-meteo.com/) (free, no auth)
- **Libraries:** `urllib`, `json`, `argparse` (stdlib only)
