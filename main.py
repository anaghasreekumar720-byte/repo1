import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import requests

# =====================
# CONFIGURATION
# =====================

API_KEY = os.environ["OPENWEATHER_KEY"]
CITY = "Kochi,IN"

SENDER = os.environ["SENDER_EMAIL"]
PASSWORD = os.environ["EMAIL_PASSWORD"]
RECEIVER = os.environ["RECEIVER_EMAIL"]

# =====================
# GET WEATHER DATA
# =====================

def get_weather():
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    print("API RESPONSE:", data)

    # Prevent KeyError
    if "main" not in data:
        print("ERROR: Weather data not found.")
        return None, None

    temp = data["main"]["temp"]
    weather = data["weather"][0]["main"]

    return temp, weather


# =====================
# SEND EMAIL
# =====================

def send_email(subject, body):
    msg = MIMEMultipart()
    msg["From"] = SENDER
    msg["To"] = RECEIVER
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER, PASSWORD)
    server.sendmail(SENDER, RECEIVER, msg.as_string())
    server.quit()


# =====================
# WEATHER CHECK
# =====================

def check_weather_and_alert():
    temp, weather = get_weather()

    if temp is None:
        print("Weather data unavailable.")
        return

    print(f"Temperature: {temp}°C")
    print(f"Condition: {weather}")

    if temp > 35 or weather.lower() in ["rain", "drizzle", "thunderstorm"]:

        subject = "🚨 Weather Alert"

        body = f"""
Weather Alert!

City: {CITY}
Temperature: {temp}°C
Condition: {weather}

Alert Triggered:
- Temperature above 35°C OR
- Rain predicted

Stay safe!
"""

        send_email(subject, body)
        print("Alert email sent.")

    else:
        print("Weather normal. No email sent.")


# =====================
# MAIN
# =====================

if __name__ == "__main__":
    check_weather_and_alert()