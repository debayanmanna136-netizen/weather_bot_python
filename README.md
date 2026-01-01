# 🌦️ CLI Weather Bot

A interactive command-line chatbot built with Python that fetches real-time weather data for any city in the world using the OpenWeatherMap API.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![API](https://img.shields.io/badge/API-OpenWeatherMap-orange?style=for-the-badge)

## 📖 Overview

This project implements a lightweight chatbot (`weather_bot.py`) that runs in your terminal. It features a retro "typing animation" effect and provides detailed weather metrics including temperature, "feels like" temp, humidity, wind speed, and general conditions.

## ✨ Features

* **Real-time Weather:** Fetches live data via OpenWeatherMap.
* **Interactive CLI:** Simple command-line interface.
* **Typing Animation:** Mimics a real bot typing out the response.
* **Detailed Metrics:** Returns Temperature (°C), Humidity, Wind Speed, and Conditions.
* **Error Handling:** Gracefully handles invalid city names or connection errors.

## 🛠️ Prerequisites

Before you begin, ensure you have met the following requirements:
* Python 3.x installed on your machine.
* An active internet connection.
* An API Key from [OpenWeatherMap](https://openweathermap.org/api) (Free tier is sufficient).

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/weather-bot.git](https://github.com/your-username/weather-bot.git)
    cd weather-bot
    ```

2.  **Install dependencies:**
    This project uses the `requests` library.
    ```bash
    pip install requests
    ```

## ⚙️ Configuration

To make the bot work, you need to add your API Key.

1.  Open `weather_bot.py`.
2.  Locate the following line:
    ```python
    API_KEY = "YOUR_API_KEY_HERE"
    ```
3.  Replace `"YOUR_API_KEY_HERE"` with your actual OpenWeatherMap API key.

> **Note:** It is best practice not to commit your actual API key to public repositories. For production use, consider using environment variables.

## 🚀 Usage

Run the bot using Python:

```bash
python weather_bot.pylopment, focusing on API integration and clean CLI design.

