import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")
# Get Riyadh weather for past week
url_riyadh = f"https://api.open-meteo.com/v1/forecast?latitude=24.71&longitude=46.67&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response_riyadh = requests.get(url_riyadh)
data_riyadh = response_riyadh.json()
print(response_riyadh.status_code)
print(data_riyadh)

# -----------------------------------------------------

# Extract the daily data
daily_data_riyadh = data_riyadh['daily']

# Create a DataFrame
df = pd.DataFrame({
    'date_riyadh': daily_data_riyadh['time'],
    'max_temp_riyadh': daily_data_riyadh['temperature_2m_max'],
    'min_temp_riyadh': daily_data_riyadh['temperature_2m_min']
})

# Convert date strings to datetime
df['date_riyadh'] = pd.to_datetime(df['date_riyadh'])

print(df)

# ----------------------------------------------------------

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date_riyadh'], df['max_temp_riyadh'], marker='o', label='Max Temp')
plt.plot(df['date_riyadh'], df['min_temp_riyadh'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Riyadh Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart_riyadh.png')
plt.show()