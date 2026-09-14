import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast?latitude=-42.8821&longitude=147.3272"
    "&current=temperature_2m,apparent_temperature,wind_speed_10m,relative_humidity_2m"
    "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&forecast_days=3"
    "&timezone=Australia%2FHobart"
    )


def load_weather_data():
    # Request JSON data and convert it to Python dictionaries and lists.
    try:
        with urlopen(WEATHER_URL, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError) as error:
        print("Could not load weather data:", error)
        return None


def display_current_weather(weather_data):
    current = weather_data["current"]  

    temperature = current["temperature_2m"]
    feels_like = current["apparent_temperature"]
    windspeed = current["wind_speed_10m"]
    humidity = current["relative_humidity_2m"]
    time = current["time"]

    print()
    print("Weather recorded at:", time)
    print("Current temperature:", temperature, "C")
    print("Feels like:", feels_like, "C")
    print("Windspeed:", windspeed, "km/h")
    print("Relative humidity:", humidity, "%")

    return


def display_three_day_forecast(weather_data):
    three_daily = weather_data["daily"]

    for index in range(len(three_daily["time"])):
        date = three_daily["time"][index]
        maximum = three_daily["temperature_2m_max"][index]
        # Add the other values here.
        minimum = three_daily["temperature_2m_min"][index]
        maximum_rain = three_daily["precipitation_probability_max"][index]

        print()
        print("Date:", date)
        print("Max temp:", maximum, "C")
        print("Min temp:", minimum, "C")
        print("Rain Prob:", maximum_rain, "%")
        if maximum_rain > 50:
            print("Warning: There is a high chance of precipitation.")
        print()
    
    return


def print_menu():
    print()
    print("Hobart Weather")
    print("1. Show current weather")
    print("2. Show three-day forecast")
    print("3. Quit")


def main():
    weather_data = load_weather_data()

    if weather_data is None:
        return

    choice = ""

    while choice != "3":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            display_current_weather(weather_data)
        elif choice == "2":
            display_three_day_forecast(weather_data)
        elif choice == "3":
            print("Goodbye")
        else:
            print("Invalid choice")


main()