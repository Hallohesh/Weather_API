import requests
   
city = input("Enter your location: ").strip()
while city == "":
    print("Enter a valid location")
    city = input("Enter your location: ").strip()

url = "https://geocoding-api.open-meteo.com/v1/search"

try:
    response = requests.get(url, params={"name": city}, timeout=10)
    response.raise_for_status()
    data = response.json()
    
    city_found = False

    if "results" in data and data["results"]:
          if len(data["results"]) == 1:
                selected_city = data["results"][0]
          else:
              for num, result in enumerate(data["results"], start=1):
                    print(num, result["name"], result["country"])
              while True:
                    try:
                        choice = int(input("enter your choice: "))
                        
                        if choice < 1 or choice > len(data["results"]):
                            print("Invalid input. Pick a number within the range")
                            continue
                        
                        selected_city = data["results"][choice - 1]
                        break
                    except ValueError:
                        print("Invalid input")
                    
          latitude = selected_city["latitude"]
          longitude = selected_city["longitude"]
          country = selected_city["country"]
          city_name = selected_city["name"]
          city_found = True
    if not city_found:
        print("Name can't be found")
    else:
        forecast_url = "https://api.open-meteo.com/v1/forecast"
        
        response = requests.get(
            forecast_url,
            params={
                'latitude':latitude,
                'longitude':longitude,
                'current':'temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m'
            },
            timeout=10
    )

        response.raise_for_status()

        data = response.json()
        
        temp = data["current"]["temperature_2m"]
        humidity = data["current"]["relative_humidity_2m"]
        app_temp = data["current"]["apparent_temperature"]
        wind_speed = data["current"]["wind_speed_10m"]
        time = data["current"]["time"]
        weather_code = data["current"]["weather_code"]

        description = {
                                0: "clear sky",
                                1: "mainly clear",
                                2: "partly cloudy",
                                3: "overcast",
                                45: "fog",
                                48: "depositing rime fog",
                                51: "light drizzle",
                                53: "moderate drizzle",
                                55: "dense drizzle",
                                56: "freezing drizzle",
                                57: "freezing drizzle",
                                61: "slight rain",
                                63: "moderate rain",
                                65: "heavy rain",
                                66: "freezing rain",
                                67: "freezing rain",
                                71: "slight snow",
                                73: "snow",
                                75: "snow",
                                77: "snow grains",
                                80: "slight rain showers",
                                81: "rain showers",
                                82: "rain showers",
                                85: "snow showers",
                                86: "snow showers",
                                95: "thunderstorm",
                                96: "thunderstorms with hail",
                                99: "thunderstorms with hail"
                                }
        
        weather_description = description.get(weather_code, "unknown weather")
        print(f"-------Weather in {city_name}, {country}------")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Apparent temperature: {app_temp}°C")
        if wind_speed is None:
            print("Wind speed: Unavailable")
        else:
            print(f"Wind speed: {wind_speed} km/h")
        print(f"Time: {time}")
        print(f"Weather code: {weather_description}")
        
except KeyError:
    print("Unexpected data received from the weather service.")

except requests.exceptions.JSONDecodeError:
    print("Response couldn't be decoded")

except(requests.exceptions.HTTPError,
       requests.exceptions.ConnectionError,
       requests.exceptions.Timeout):
    print("Sorry! your network is not stable at the moment. Try again later!")
    