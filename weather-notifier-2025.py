"""
Created 2025
Based on a web tutorial
Author: Piotr M
"""

import requests
from win10toast import ToastNotifier

#City params
city = "Wroclaw"
geo_url = 'https://geocoding-api.open-meteo.com/v1/search'
geo_params = {"name": city, "count": 1}
#Weather params
weather_url = 'https://api.open-meteo.com/v1/forecast'


def main():
    """Main function."""

    #Get city data
    geo_res = requests.get(geo_url, params=geo_params).json()

    if "results" in geo_res:
        lat = geo_res["results"][0]["latitude"]
        lon = geo_res["results"][0]["longitude"]

        weather_params = {
                    "latitude": lat,
                    "longitude": lon,
                    "current_weather": True
                    }

        #Get weather data
        weather_res = requests.get(weather_url, params=weather_params).json()

        if "current_weather" in weather_res:
            temp = weather_res["current_weather"]["temperature"]
            wind = weather_res["current_weather"]["windspeed"]
            weather_info = f"{city}: {temp}°C, Wind {wind} km/h"

            print("Weather:", weather_info)

            #Windows notification
            toaster = ToastNotifier()
            toaster.show_toast(title="Weather Update", msg=weather_info, duration=5)

        else:
            print("Weather data not found")

    else:
        print("City not found")


if __name__ == "__main__":
    main()