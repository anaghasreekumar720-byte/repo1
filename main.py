import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import requests

# =========================
# CONFIG (FROM GITHUB SECRETS)
# =========================
API_KEY = os.environ["OPENWEATHER_KEY"]
CITY = "Kochi"

SENDER = os.environ["SENDER_EMAIL"]
PASSWORD = os.environ["EMAIL_PASSWORD"]
RECEIVER = os.environ["RECEIVER_EMAIL"]

# =========================
# FETCH WEATHER DATA
# =========================
def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    temp = data["main"]["temp"]
    weather = data["weather"][0]["main"]

    return temp, weather

# =========================
# EMAIL FUNCTION
# =========================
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

# =========================
# CHECK CONDITIONS
# =========================
def check_weather_and_alert():
    temp, weather = get_weather()

    print(f"Temperature: {temp}")
    print(f"Weather: {weather}")

    # ALERT CONDITION
    if temp > 35 or weather.lower() in ["rain", "drizzle", "thunderstorm"]:
        subject = "🚨 Weather Alert!"

        body = f"""
        Weather Alert!

        City: {CITY}
        Temperature: {temp}°C
        Condition: {weather}

        ⚠ Stay safe!
        """

        send_email(subject, body)
        print("Alert email sent!")

    else:
        print("Weather normal. No alert sent.")

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    check_weather_and_alert()