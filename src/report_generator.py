import pandas as pd
from datetime import datetime


def save_report(city, temp, humidity, weather, wind_speed):

    report = {
        "City": [city],
        "Temperature": [temp],
        "Humidity": [humidity],
        "Weather": [weather],
        "Wind Speed": [wind_speed],
        "Timestamp": [datetime.now()]
    }

    df = pd.DataFrame(report)

    filename = f"reports/{city}_weather_report.csv"

    df.to_csv(filename, index=False)

    print(f"\nCSV report saved in reports/: {filename}")