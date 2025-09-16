import requests

def get_weather(city, api_key):
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
        response = requests.get(url)
        data = response.json()

        # Error handling
        if "error" in data:
            print("❌ Error:", data["error"]["message"])
            return

        # Extract data
        city_name = data["location"]["name"]
        country = data["location"]["country"]
        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        humidity = data["current"]["humidity"]
        wind_speed = data["current"]["wind_kph"]

        # Display
        print(f"\n🌍 Weather in {city_name}, {country}")
        print(f"🌡 Temperature: {temp}°C")
        print(f"☁ Condition: {condition}")
        print(f"💧 Humidity: {humidity}%")
        print(f"🌬 Wind Speed: {wind_speed} km/h")

    except Exception as e:
        print("⚠ Something went wrong:", e)


if __name__ == "__main__":
    api_key = "13f48232b80548659d8160354251609"  # your WeatherAPI key
    city = input("Enter city name: ")
    get_weather(city, api_key)
