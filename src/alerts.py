def generate_alerts(temp, humidity, weather, wind_speed):

    alerts = []

    if temp >= 40:
        alerts.append("🔥 Heat Wave Alert")

    elif temp >= 35:
        alerts.append("⚠ High Temperature Alert")

    if humidity >= 80:
        alerts.append("💧 High Humidity Alert")

    if "rain" in weather.lower():
        alerts.append("🌧 Rain Alert")

    if wind_speed >= 15:
        alerts.append("💨 Strong Wind Alert")

    return alerts