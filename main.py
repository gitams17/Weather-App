import requests
import json

city = input("Enter the name of the city: ")

url = f"http://api.weatherapi.com/v1/current.json?key=80b3ab5274d54598b78172443252109&q={city}&aqi=no"

r = requests.get(url)
# print(r.text)
wdic = json.loads(r.text)
w = wdic["current"]["temp_c"]
print(f"The current temperature in {city} is {w} degrees celsius")
