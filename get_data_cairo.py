import requests
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Cairo weather for past week
url_cairo = f"https://api.open-meteo.com/v1/forecast?latitude=30.03&longitude=31.23&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response_cairo = requests.get(url_cairo)
data_cairo = response_cairo.json()
print(response_cairo.status_code)
print(data_cairo)

# -----------------------------------------------------

# Extract the daily data
daily_data_cairo = data_cairo['daily']

# Create a DataFrame
df = pd.DataFrame({
    'date_cairo': daily_data_cairo['time'],
    'max_temp_cairo': daily_data_cairo['temperature_2m_max'],
    'min_temp_cairo': daily_data_cairo['temperature_2m_min']
})

# Convert date strings to datetime
df['date_cairo'] = pd.to_datetime(df['date_cairo'])

print(df)

# ----------------------------------------------------------

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date_cairo'], df['max_temp_cairo'], marker='o', label='Max Temp')
plt.plot(df['date_cairo'], df['min_temp_cairo'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Cairo Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart_cairo.png')
plt.show()

# ---------------------------------------------------------

# Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/cairo_weather.csv', index=False)
print("Data saved to data/cairo_weather.csv")