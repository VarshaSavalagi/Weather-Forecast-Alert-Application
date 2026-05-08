import os

from src.weather_api import fetch_weather
from src.alerts import generate_alerts
from src.visualization import generate_chart
from src.report_generator import save_report
from src.simulation import load_simulation_data


# AUTO CREATE FOLDERS
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("images", exist_ok=True)


print("\n🌦 WEATHER FORECAST & ALERT APPLICATION")

city = input("\nEnter City Name: ").strip()

print("\nChoose Mode")
print("1. Live API")
print("2. Simulation")

mode = input("\nEnter Choice: ").strip()


try:

    # LIVE API MODE
    if mode == "1":

        data = fetch_weather(city)

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

    # SIMULATION MODE
    else:

        print("\n🔄 Running Simulation Mode...")

        city_data = load_simulation_data()

        city_key = city.lower()

        if city_key not in city_data:
            print("\n❌ City Not Found in Simulation Data")
            exit()

        selected = city_data[city_key]

        temp = selected["temp"]
        humidity = selected["humidity"]
        weather = selected["weather"]
        wind_speed = selected["wind_speed"]

    # DISPLAY WEATHER
    print("\n===== CURRENT WEATHER =====")

    print(f"City: {city}")
    print(f"Temperature: {temp} °C")
    print(f"Humidity: {humidity}%")
    print(f"Weather: {weather}")
    print(f"Wind Speed: {wind_speed} m/s")

    # ALERTS
    alerts = generate_alerts(
        temp,
        humidity,
        weather,
        wind_speed
    )

    print("\n===== ALERTS =====")

    if alerts:

        for alert in alerts:
            print(alert)

    else:
        print("✅ No Alerts")

    # SAVE REPORT
    save_report(
        city,
        temp,
        humidity,
        weather,
        wind_speed
    )

    # GENERATE GRAPH
    generate_chart(
        city,
        temp,
        humidity,
        wind_speed
    )

    print("\n✅ Project Executed Successfully")

except Exception as e:

    print("\n❌ Error:", e)