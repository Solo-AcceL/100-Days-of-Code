import requests
# import os
from twilio.rest import Client

API_KEY = "d2c6f4585b9f76a9376f177efaa8ba2c"
# LAT = 28.704060
# LONG = 77.102493
LAT = 5.980408
LONG = 116.073456
API_URL = "https://api.openweathermap.org/data/2.5/onecall"
account_sid = "ACc9ce91b285ea6cd2962c88685ac3b355"
auth_token = "88bf4e91f19cd765fe02092ab30cbd7e"
parameters = {
    "lat": LAT,
    "lon": LONG,
    "exclude": "daily,minutely,current",
    "appid": API_KEY,
}

response = requests.get(API_URL, params=parameters)
data = response.json()
hourly_data = data["hourly"]
weather_data = hourly_data[:12]

rain = False
for data in weather_data:
    condition = data["weather"][0]["id"]
    if int(condition) < 700:
        rain = True

if rain:
    client = Client(account_sid, auth_token)
    message = client.messages \
        .create(
        body="It's gonna RAIN today!!! Bring an Umbrella ☂",
        from_='+18126253554',
        to='+918076618129'
    )
    print(message.status)