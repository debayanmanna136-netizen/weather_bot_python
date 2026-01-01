import requests
import time

def bot_reply(text):
    """Typing animation"""
    print("Getting weather info", end="", flush=True)
    for _ in range(5):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print("\n", end="")

    # Type text letter-by-letter
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print("\n")


API_KEY = " " #Your API key here#  
BASE_URL = " " #Your URL here#


def get_weather(city):
    try:
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data["cod"] == "404":
            return "City not found ❌. Please enter a valid name."

        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        weather = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        result = (
            f"🌤  Weather in {city.title()}\n"
            f"Temperature: {temp}°C\n"
            f"Feels Like: {feels_like}°C\n"
            f"Condition: {weather}\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind} m/s"
        )
        return result

    except:
        return "⚠ Something went wrong. Please check your internet connection or API."


print("Weather Bot 🤖: Ask me about weather!")
print("Example: weather kolkata\nType 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "bye":
        bot_reply("Goodbye! Stay safe 🌦")
        break

    if user.startswith("weather"):
        city = user.replace("weather", "").strip()
        if not city:
            bot_reply("Please mention a city name. Example: weather delhi")
        else:
            weather_text = get_weather(city)
            bot_reply(weather_text)
    else:
        bot_reply("I only give weather updates for now! Try: weather london")
