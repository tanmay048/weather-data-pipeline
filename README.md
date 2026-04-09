# 🌤️ Weather Data Pipeline System

## 📌 Project Overview

The Weather Data Pipeline System is an end-to-end ETL (Extract, Transform, Load) application built using Python. It collects real-time weather data from the OpenWeatherMap API, processes and validates the data, stores it in a structured SQLite database, and generates automated reports and alerts.

### 🎯 Objectives

* Automate weather data collection
* Ensure data quality through validation
* Store historical weather data for analysis
* Generate insights and alerts for decision-making

---

## ⚙️ Features

* 🌐 Real-time API integration (OpenWeatherMap)
* 🗄️ SQLite database with normalized tables
* 🔄 Complete ETL pipeline (Extract, Transform, Load)
* ✅ Data validation checks
* ⏰ Automated scheduling (hourly execution)
* 📊 Weather reporting system
* 🚨 Alert generation (high temperature & humidity)
* 📜 Logging and monitoring

---

## 🏗️ Architecture Overview

The system follows a modular architecture:

* **API Layer** → Fetches real-time weather data
* **ETL Pipeline** → Processes and stores data
* **Validation Layer** → Ensures data quality
* **Database Layer** → Stores structured data
* **Reporting Layer** → Generates insights and alerts
* **Scheduler** → Automates data collection

---

## 📁 Project Structure

```
weather-pipeline/
│── src/
│   ├── database.py
│   ├── api_client.py
│   ├── etl_pipeline.py
│   ├── validator.py
│   ├── reporter.py
│   ├── scheduler.py
│   ├── config.py
│
│── database/
│   └── weather.db
│
│── logs/
│   └── log.txt
│
│── reports/
│   └── report.txt
│
│── main.py
│── requirements.txt
│── README.md
```

---

## 🛠️ Technologies Used

* Python 🐍
* SQLite 🗄️
* Requests (API handling)
* Pandas (optional for analysis)

---

## 🔗 API Documentation

### OpenWeatherMap API

**Endpoint:**

```
http://api.openweathermap.org/data/2.5/weather
```

**Parameters:**

* `q` → City name
* `appid` → API key
* `units` → metric

**Example Request:**

```
?q=Mumbai&appid=YOUR_API_KEY&units=metric
```

**Sample Response:**

```json
{
  "main": {
    "temp": 30,
    "humidity": 70
  }
}
```

---

## 🗄️ Database Schema

### 1. cities

* city_id (Primary Key)
* city_name

### 2. weather

* id (Primary Key)
* city_id (Foreign Key)
* temperature
* humidity
* pressure
* wind_speed
* condition
* timestamp

### 3. logs

* id
* message
* created_at

---

## 🔄 ETL Workflow

1. **Extract**
   Fetch weather data from API

2. **Transform**
   Validate temperature and humidity ranges

3. **Load**
   Store processed data into SQLite database

4. **Report**
   Generate alerts and display insights

---

## 🧪 Data Validation

* Temperature range check (-50°C to 60°C)
* Humidity range check (0% to 100%)

---

## 🚨 Alerts

* 🔥 High Temperature Alert (>30°C)
* 💧 High Humidity Alert (>75%)

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd weather-pipeline
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Add API Key

Open `src/config.py` and add:

```
API_KEY = "your_api_key_here"
```

### 4. Run the project

```
python main.py
```

---

## 📊 Sample Output

```
🚀 Running Pipeline...

✅ Data inserted for Mumbai
✅ Data inserted for Delhi

📊 WEATHER REPORT

Mumbai | 30°C | 70%
🔥 High Temp Alert: Mumbai
```

---

## 🧪 Testing

* Tested API error handling
* Validated incorrect data scenarios
* Verified database insertions
* Checked alert generation logic

---

## 📸 Screenshots

(Add screenshots of:)

* Terminal output
* Database (SQLite view)
* Project folder structure

---

## 🚀 Project Level

This project implements:

* **Option 2 (Standard Version)** → Multiple cities with scheduling
* With additional features from **Option 3 (Advanced Version)** → Alerts and monitoring

---

## 🔮 Future Enhancements

* Dashboard using Streamlit / Power BI
* Email/SMS alerts
* Cloud deployment (AWS/GCP)
* Advanced scheduling (Cron / Airflow)

---

## 👨‍💻 Author

Tanmay Choudhary

---
