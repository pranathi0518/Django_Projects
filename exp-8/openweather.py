import requests
api_key = "44fc42dd2e343b488294663b14da6bc1"
city = "bhimavaram"
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
response = requests.get(url)
if response.status_code == 200:
    weather_data = response.json()
    print(f"Temperature:{weather_data['main']['temp']}k")
    print(f"Weather:{weather_data['weather'][0]['description']}")
else:
    print("failed to fetch data")