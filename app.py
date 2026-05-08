import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import json
import os

from src.alerts import generate_alerts


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌦",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🌦 Weather Forecast & Alert Dashboard")

st.markdown("---")


# =====================================================
# LOAD WEATHER DATA
# =====================================================

with open("data/sample_weather.json", "r") as file:

    data = json.load(file)

cities = data["cities"]


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("🌍 Select City")

selected_city = st.sidebar.selectbox(
    "Choose City",
    list(cities.keys())
)


# =====================================================
# GET CITY DATA
# =====================================================

city_data = cities[selected_city]

temp = city_data["temp"]

humidity = city_data["humidity"]

weather = city_data["weather"]

wind_speed = city_data["wind_speed"]


# =====================================================
# GENERATE ALERTS
# =====================================================

alerts = generate_alerts(
    temp,
    humidity,
    weather,
    wind_speed
)


# =====================================================
# WEATHER METRICS
# =====================================================

st.subheader("📌 Current Weather")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🌡 Temperature",
    f"{temp} °C"
)

col2.metric(
    "💧 Humidity",
    f"{humidity}%"
)

col3.metric(
    "🌬 Wind Speed",
    f"{wind_speed} m/s"
)

col4.metric(
    "☁ Weather",
    weather
)


st.markdown("---")


# =====================================================
# ALERT SECTION
# =====================================================

st.subheader("⚠ Weather Alerts")

if alerts:

    for alert in alerts:

        st.warning(alert)

else:

    st.success("✅ No Alerts")


st.markdown("---")


# =====================================================
# CHART DATA
# =====================================================

chart_data = pd.DataFrame({

    "Metric": [
        "Temperature",
        "Humidity",
        "Wind Speed"
    ],

    "Value": [
        temp,
        humidity,
        wind_speed
    ]
})


# =====================================================
# VISUALIZATION
# =====================================================

st.subheader("📊 Weather Visualization")

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(
    chart_data["Metric"],
    chart_data["Value"]
)

ax.set_title(
    f"Weather Metrics - {selected_city.title()}"
)

ax.set_ylabel("Values")

st.pyplot(fig)


# =====================================================
# SAVE GRAPH AUTOMATICALLY
# =====================================================

os.makedirs("outputs", exist_ok=True)

chart_path = f"outputs/{selected_city}_dashboard_chart.png"

fig.savefig(chart_path)

st.success(
    f"✅ Chart Saved Successfully: {chart_path}"
)


st.markdown("---")


# =====================================================
# WEATHER DATA TABLE
# =====================================================

st.subheader("📄 Weather Data Table")

st.dataframe(chart_data)


# =====================================================
# DOWNLOAD CSV REPORT
# =====================================================

csv_data = pd.DataFrame({

    "City": [selected_city],

    "Temperature": [temp],

    "Humidity": [humidity],

    "Weather": [weather],

    "Wind Speed": [wind_speed]
})

csv = csv_data.to_csv(index=False).encode("utf-8")

st.download_button(

    label="⬇ Download Weather Report CSV",

    data=csv,

    file_name=f"{selected_city}_weather_report.csv",

    mime="text/csv"
)


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption("Built using Python + Streamlit")