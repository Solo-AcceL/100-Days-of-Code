import requests
import datetime as dt

LAT = 28.704060
LONG = 77.102493

parameters = {
    "lat": LAT,
    "lng": LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
data = response.json()

sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

print(sunrise)
print(sunset)

today_hour = dt.datetime.now().hour
print(today_hour)