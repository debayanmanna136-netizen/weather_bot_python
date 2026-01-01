**Title:
Weather Bot (Python)**

**Description:**
This is a Python-based console application that fetches real-time weather information for a given city using the OpenWeatherMap API.
The bot interacts with users via text input and displays weather details in a clean, readable format with a typing-style animation.

**Features:**

1. Fetches live weather data for any city

2. Shows temperature, feels-like temperature, humidity, wind speed, and weather condition

3. Uses a typing animation to improve command-line interaction

4. Handles invalid city names and network or API errors gracefully

5. Simple and beginner-friendly command-line interface

Tech Stack : Python

1. Requests library

2. OpenWeatherMap API

3. JSON data handling

4. Command-line interface

**How to Run:**

Step 1: Clone the repository
Download the project from GitHub to your local system using git and move into the project directory.

Step 2: Install dependencies
Install the required Python dependency (requests) using pip before running the program.

Step 3: Set up the API key
This project uses the OpenWeatherMap API, which requires an API key.

Create a free account on the OpenWeatherMap website and generate an API key.
Store this API key as an environment variable named WEATHER_API_KEY on your system.

On Windows, set the environment variable using PowerShell and restart the terminal.
On macOS or Linux, export the environment variable in the terminal session.

Step 4: Run the application
Execute the Python script from the terminal to start the Weather Bot.

**Usage Example:**

After launching the bot, type:
weather kolkata

The bot will respond with the current weather information for Kolkata.

To exit the program, type:
bye

API Key Note:

For security reasons, the API key is not hardcoded in the source code.
It is read from an environment variable instead, making the project safe to share publicly on GitHub and aligned with real-world development practices.

**Learning Outcome:**

1. This project helped me learn:

2. How to integrate external APIs in Python

3. How to work with JSON responses

4. How to handle user input and errors effectively

5. How to use environment variables for sensitive data

6. How to build interactive command-line applications
