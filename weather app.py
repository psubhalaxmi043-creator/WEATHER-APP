import requests

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        humidity = current["humidity"]
        weather = current["weatherDesc"][0]["value"]
        wind = current["windspeedKmph"]

        print("\n" + "=" * 40)
        print("          WEATHER APP")
        print("=" * 40)

        print("City:", city)
        print("Temperature:", temperature, "°C")
        print("Feels Like:", feels_like, "°C")
        print("Weather:", weather)
        print("Humidity:", humidity, "%")
        print("Wind Speed:", wind, "km/h")

        print("=" * 40)

    else:
        print("Unable to get weather information.")

except Exception as e:
    print("Error:", e)