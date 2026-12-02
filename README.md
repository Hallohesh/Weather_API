# Weather API

A Python command-line application that retrieves current weather information for a location using the Open-Meteo API.

## Features

- Search for locations by city name.
- Display multiple matching locations for user selection.
- Retrieve current temperature and humidity.
- Display apparent (feels-like) temperature.
- Display wind speed when available.
- Convert weather codes into readable descriptions.
- Handle invalid input and common API request errors.

## Technologies Used

- Python
- Requests library
- Open-Meteo Geocoding API
- Open-Meteo Forecast API

## Installation

1. Clone this repository.
2. Install the required library:

   ```bash
   pip install requests
   ```

## Usage

Run the application from your terminal:

```bash
python weatherapi.py
```

Enter a city name when prompted. If multiple locations are found, select your preferred result to view its current weather information.

## API Sources

- [Open-Meteo Geocoding API](https://geocoding-api.open-meteo.com/)
- [Open-Meteo Forecast API](https://open-meteo.com/en/docs)