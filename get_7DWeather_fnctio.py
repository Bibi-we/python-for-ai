# -----------------------------
# 1️⃣ Import libraries
# -----------------------------
import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# 2️⃣ Define the function
# -----------------------------
def get_weather(city):
    # Coordinates for a few common cities
    city_coords = {
        "Paris": (48.85, 2.35),
        "Helsinki": (60.17, 24.94),
        "London": (51.51, -0.13),
        "Berlin": (52.52, 13.41),
        "New York": (40.71, -74.01)
    }

    # Check if city exists
    if city not in city_coords:
        print(f"City '{city}' not found. Please add coordinates to the city list.")
        return

    lat, lon = city_coords[city]

    # Calculate date range
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    # Build API URL
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&start_date={start_date}&end_date={end_date}"
        f"&daily=temperature_2m_max,temperature_2m_min"
        f"&timezone=auto"
    )

    # Get the data
    response = requests.get(url)
    data = response.json()

    # Extract daily data
    daily_data = data.get('daily', {})
    if not daily_data:
        print("No 'daily' data found in API response.")
        return

    # Create DataFrame
    df = pd.DataFrame({
        'date': daily_data['time'],
        'max_temp': daily_data['temperature_2m_max'],
        'min_temp': daily_data['temperature_2m_min']
    })
    df['date'] = pd.to_datetime(df['date'])

    # Create chart
    plt.figure(figsize=(10, 6))
    plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
    plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')
    plt.xlabel('Date')
    plt.ylabel('Temperature (°C)')
    plt.title(f'{city} Weather - Past 7 Days')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save folder
    if not os.path.exists('data'):
        os.makedirs('data')

    chart_path = f"data/{city.lower()}_weather_chart.png"
    plt.savefig(chart_path)
    plt.show()

    csv_path = f"data/{city.lower()}_weather.csv"
    df.to_csv(csv_path, index=False)

    print(f"✅ Data saved to {csv_path}")
    print(f"✅ Chart saved to {chart_path}")

    # Return DataFrame for interactive use
    return df

# -----------------------------
# 3️⃣ Call the function here
# -----------------------------
# Run this AFTER the function definition
df = get_weather("Helsinki")  # This fetches data and creates chart/CSV

# Optional: view the DataFrame
df.head()  # or just type df to see the full table
