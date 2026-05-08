import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


def generate_chart(city, temp, humidity, wind_speed):

    metrics = ["Temperature", "Humidity", "Wind Speed"]

    values = [temp, humidity, wind_speed]

    plt.figure(figsize=(8, 5))

    sns.barplot(x=metrics, y=values)

    plt.title(f"Weather Metrics - {city}")

    plt.xlabel("Metrics")

    plt.ylabel("Values")

    filename = f"outputs/{city}_chart.png"

    plt.savefig(filename)

    # GRAPH POPUP
    plt.show()

    print(f"\nChart saved in outputs/: {filename}")