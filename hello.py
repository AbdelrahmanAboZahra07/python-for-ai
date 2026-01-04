import requests

# We need coordinates to get weather data
latitude = 30.03   # Paris latitude
longitude = 31.23   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data["current"]["temperature_2m"])
