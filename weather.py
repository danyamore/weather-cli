import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=55.75&longitude=37.62&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)

data = response.json()

weather = data["current"]
temp = weather["temperature_2m"]
wind = weather["wind_speed_10m"]

print(f"Погода в Москве сейчас: {temp}°C, скорость ветра: {wind} км/ч")
