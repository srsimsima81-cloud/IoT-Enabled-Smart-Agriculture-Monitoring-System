# 🌱 AgriSense AI - IoT-Enabled Smart Agriculture Monitoring System 🚜

## 📌 Overview

AgriSense AI is an IoT-powered Smart Agriculture Monitoring System designed to monitor critical environmental parameters affecting crop growth and automate irrigation decisions. The system continuously tracks soil moisture, temperature, humidity, light intensity, and water level, providing real-time insights through an interactive dashboard.

This project demonstrates the practical application of IoT, sensor data analytics, automation, and real-time monitoring in modern agriculture. It is implemented using Python-based sensor simulation and a Streamlit dashboard, making it accessible even without physical hardware.

---

## 🎯 Problem Statement

Traditional agricultural practices often rely on manual field inspections and fixed irrigation schedules, leading to:

* Water wastage
* Over-irrigation and under-irrigation
* Delayed response to environmental changes
* Reduced crop productivity
* Increased labor requirements

AgriSense AI addresses these challenges by providing intelligent monitoring, automated decision-making, and real-time visualization of farm conditions.

---

## 🚀 Key Features

### 🌱 Smart Environmental Monitoring

* Soil Moisture Monitoring
* Temperature Monitoring
* Humidity Monitoring
* Light Intensity Monitoring
* Water Level Monitoring

### 🤖 Intelligent Automation

* Automatic irrigation decision logic
* Soil dryness detection
* High temperature detection
* Real-time alert generation

### 📊 Advanced Dashboard

* Live sensor data visualization
* Interactive trend charts
* Pump status monitoring
* Alert display panel
* Modern AgriTech-inspired UI

### 📝 Data Logging

* Continuous sensor data logging
* CSV-based historical records
* Trend analysis support

---

## 🏗 System Architecture

```text
Sensors / Simulation
        │
        ▼
Data Acquisition Layer
        │
        ▼
Threshold Processing Engine
        │
        ├── Soil Moisture Analysis
        ├── Temperature Analysis
        ├── Humidity Analysis
        ├── Water Level Analysis
        │
        ▼
Decision Engine
        │
        ├── Pump ON/OFF
        ├── Alert Generation
        │
        ▼
Dashboard Visualization
        │
        ▼
CSV Data Logging
```

---

## 🔧 Technologies Used

### Programming Languages

* Python

### Libraries

* Pandas
* Streamlit
* NumPy
* Matplotlib

### IoT Concepts

* Sensor Simulation
* Data Acquisition
* Real-Time Monitoring
* Threshold-Based Automation
* Smart Irrigation Logic

### Development Tools

* Visual Studio Code
* Git
* GitHub

### Optional IoT Extensions

* ESP32
* Arduino
* Wokwi Simulation
* ThingSpeak
* MQTT

---

## 📂 Project Structure

```text
AgriSense-AI/
│
├── dashboard/
│   └── app.py
│
├── python_simulation/
│   └── sensor_sim.py
│
├── data/
│   └── sensor_data.csv
│
├── images/
│
├── outputs/
│
├── docs/
│
├── circuit_diagram/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AgriSense-AI.git
cd AgriSense-AI
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

### Step 1: Start Sensor Simulation

```bash
python python_simulation/sensor_sim.py
```

This continuously generates virtual sensor readings and stores them in:

```text
data/sensor_data.csv
```

---

### Step 2: Launch Dashboard

Open another terminal and run:

```bash
streamlit run dashboard/app.py
```

Open the browser:

```text
http://localhost:8501
```

---

## 📈 Sample Sensor Data

| Time     | Soil Moisture | Temperature | Humidity | Water Level | Pump | Alert            |
| -------- | ------------- | ----------- | -------- | ----------- | ---- | ---------------- |
| 17:07:33 | 12            | 39          | 55       | 66          | ON   | SOIL DRY         |
| 17:08:54 | 42            | 43          | 86       | 46          | OFF  | HIGH TEMPERATURE |
| 17:09:00 | 63            | 31          | 80       | 57          | OFF  | NORMAL           |

---

## 🚨 Alert Logic

### Soil Dryness Detection

```python
if soil_moisture < 30:
    pump = "ON"
    alert = "SOIL DRY"
```

### High Temperature Detection

```python
if temperature > 40:
    alert = "HIGH TEMPERATURE"
```

---

## 📊 Dashboard Features

* Live Sensor Monitoring
* Soil Moisture Trend Analysis
* Temperature Trend Analysis
* Humidity Trend Analysis
* Water Level Monitoring
* Real-Time Alerts
* Pump Status Visualization
* Interactive Data Table

---




## 🎓 Learning Outcomes

Through this project, the following concepts were explored:

* Internet of Things (IoT)
* Smart Agriculture Systems
* Sensor Data Processing
* Data Visualization
* Automation Logic
* Real-Time Monitoring
* Dashboard Development
* Python Programming
* GitHub Project Management

---

## 🔮 Future Enhancements

* ESP32 Hardware Integration
* MQTT Communication
* ThingSpeak Cloud Integration
* Mobile Notifications
* AI-Based Irrigation Prediction
* Weather Forecast Integration
* Machine Learning for Crop Analytics
* Multi-Farm Monitoring Support

---

## 💼 Career Relevance

This project demonstrates skills relevant to:

* IoT Engineer
* Embedded Systems Engineer
* Automation Engineer
* Smart Agriculture Developer
* Data Analyst
* Python Developer
* Electronics Engineer
* Full Stack IoT Developer

---

