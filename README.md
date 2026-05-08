# Weather Forecast & Alert Application

## 🌦 Project Overview

The **Weather Forecast & Alert Application** is a Python-based project that fetches weather information for different cities and generates alerts based on weather conditions such as:

* High Temperature
* Rain
* Humidity
* Strong Wind

The application supports:

* Live Weather API mode
* Simulation mode using sample weather data
* CSV report generation
* Weather visualization graphs
* Interactive Streamlit dashboard

This project is designed for students to demonstrate:

* Python programming
* API integration
* Automation
* Data visualization
* Alert systems
* Dashboard development

---

# 📌 Problem Statement

People often manually check weather applications for updates.
This project automates weather monitoring and alert generation.

The system helps users quickly understand important weather conditions and receive alerts automatically.

---

# 🌍 Industry Relevance

Weather forecasting systems are widely used in:

* Logistics & Transportation
* Agriculture
* Travel & Tourism
* Event Management
* Disaster Management
* Public Safety
* Renewable Energy

This project demonstrates real-world concepts used in:

* Weather Monitoring Systems
* Alert Engines
* Automation Platforms
* Dashboard Applications
* Data Processing Systems

---

# 🚀 Features

## ✅ Live Weather API Integration

Fetch real-time weather using OpenWeatherMap API.

---

## ✅ Simulation Mode

Run the project without API keys using sample weather data.

---

## ✅ Weather Alerts

Generate alerts for:

* High Temperature
* Heat Wave
* Rain
* High Humidity
* Strong Wind

---

## ✅ CSV Report Generation

Automatically saves weather reports in CSV format.

---

## ✅ Graph Visualization

Automatically generates and saves weather charts.

---

## ✅ Streamlit Dashboard

Interactive dashboard with:

* City selection
* Weather metrics
* Alerts
* Charts
* CSV download

---

## ✅ Beginner-Friendly

Easy-to-understand modular Python project structure.

---

# 🛠 Tech Stack

| Technology | Purpose               |
| ---------- | --------------------- |
| Python     | Core Programming      |
| Requests   | API Calls             |
| JSON       | Data Handling         |
| Pandas     | Report Generation     |
| Matplotlib | Visualization         |
| Streamlit  | Dashboard             |
| dotenv     | Environment Variables |

---

# 📂 Folder Structure

```text
Weather-Forecast-Alert-Application/
│
├── data/
│   └── sample_weather.json
│
├── outputs/
│   └── Generated charts
│
├── reports/
│   └── CSV reports
│
├── images/
│   └── Screenshots
│
├── src/
│   ├── weather_api.py
│   ├── alerts.py
│   ├── visualization.py
│   ├── report_generator.py
│   ├── simulation.py
│   └── config.py
│
├── docs/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── app.py
└── main.py
```

---

# 🔑 API Setup Instructions

## Step 1 — Create OpenWeatherMap Account

Visit:

[OpenWeatherMap API](https://openweathermap.org/api?utm_source=chatgpt.com)

Create a free account.

---

## Step 2 — Generate API Key

Go to API Keys section and copy your API key.

---

## Step 3 — Configure `.env`

Create `.env` file:

```env
API_KEY=your_api_key_here
```

---

# ⚠ Important

Never upload:

```text
.env
```

to GitHub.

Use:

```text
.env.example
```

instead.

---

# ▶ How To Run

# 1️⃣ Create Virtual Environment

## Windows

```bash
python -m venv venv
```

---

# 2️⃣ Activate Environment

## Windows PowerShell

```bash
venv\Scripts\activate
```

---

# 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

# 4️⃣ Run Main Application

```bash
python main.py
```

---

# 5️⃣ Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

# 🧪 Simulation Mode

Use simulation mode if API key is unavailable.

Available cities:

* Pune
* Belagavi
* Mumbai
* Delhi
* Bangalore

---

# 📊 Sample Output

```text
===== CURRENT WEATHER =====

City: Pune
Temperature: 34 °C
Humidity: 58%
Weather: clear sky
Wind Speed: 5 m/s
```

---

# ⚠ Sample Alerts

```text
⚠ High Temperature Alert
🌧 Rain Alert
💧 High Humidity Alert
💨 Strong Wind Alert
```

---

# 📈 Generated Outputs

## outputs/

Automatically generated charts:

```text
Pune_chart.png
Mumbai_chart.png
```

---

## reports/

Automatically generated reports:

```text
Pune_weather_report.csv
```
---

# 📚 Learning Outcomes

* Python project structuring
* API integration
* JSON parsing
* Error handling
* Data visualization
* CSV report generation
* Dashboard development
* Alert system implementation
* GitHub project management

---

# 💡 Future Enhancements

Possible improvements:

* SMS Alerts
* Email Notifications
* AQI Monitoring
* Weather Forecast Maps
* Multi-city Dashboard
* Real-time Notifications
* Database Integration
* Docker Deployment

---

