# 🏭 Digital Factory Monitoring System

A Python-based Industry 4.0 project that simulates production machines, generates realistic sensor data, stores it in a MySQL database, and analyzes manufacturing Key Performance Indicators (KPIs) for factory monitoring and operational insights.

This project demonstrates an end-to-end Digital Factory workflow using Python, MySQL, SQL, Object-Oriented Programming (OOP), and Power BI.

---

# 🚀 Project Overview

Modern manufacturing plants continuously monitor machines using sensors to improve productivity, reduce downtime, and support predictive maintenance.

This project simulates a digital factory where multiple production machines generate real-time sensor data including:

- Temperature
- Vibration
- Power Consumption
- RPM
- Machine Status

The generated data is stored in MySQL and analyzed using SQL queries and Python to calculate manufacturing KPIs.

---

# ✨ Features

- Production machine simulation using OOP
- Dynamic sensor data generation
- Machine state simulation
- MySQL database integration
- Manufacturing KPI analysis
- Professional project structure
- Git version control
- GitHub portfolio project
- Power BI dashboard (In Progress)

---

# ⚙️ Technologies Used

- Python 3
- MySQL
- SQL
- Git
- GitHub
- Object-Oriented Programming (OOP)
- VS Code
- Power BI (In Progress)

---

# 🏭 Simulated Machines

| Machine ID | Machine Name |
|------------|----------------------|
| M001 | Assembly Station |
| M002 | Packing Station |
| M003 | Inspection Station |

---

# 📊 Generated Sensor Data

Each machine continuously generates:

- Temperature (°C)
- Vibration (mm/s)
- Power Consumption (kW)
- RPM
- Timestamp
- Machine Status

Machine states include:

- Running
- Idle
- Maintenance
- Fault

---

# 📈 Manufacturing KPIs

The analytics module calculates:

### Machine Performance

- Machine Utilization
- Fault Percentage
- Idle Percentage
- Maintenance Percentage

### Machine Health

- Average Temperature
- Average Vibration
- Average Power Consumption
- Average RPM

### Peak Analysis

- Maximum Temperature
- Maximum Vibration
- Hottest Machine
- Highest Power Consumer

### Production Statistics

- Total Sensor Records
- Records per Machine
- Machine State Distribution

---

# 🗂️ Project Structure

```
digital_factory_monitor/

├── analytics/
│   └── kpi_analysis.py
│
├── config/
│
├── dashboard/
│
├── database/
│   └── db_connection.py
│
├── data_generator/
│
├── docs/
│
├── logs/
│
├── models/
│
├── reports/
│
├── simulator/
│   ├── machine.py
│   └── simulator.py
│
├── tests/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🏗️ Project Workflow

```
Production Machine Simulation
            │
            ▼
Random Sensor Data Generation
            │
            ▼
MySQL Database Storage
            │
            ▼
SQL Queries
            │
            ▼
Python Analytics
            │
            ▼
Manufacturing KPIs
            │
            ▼
Power BI Dashboard
```

---

# 🗄️ Database

Database:

```
digital_factory
```

Tables:

- machines
- sensor_data

Sensor data includes:

- Machine ID
- Timestamp
- Temperature
- Vibration
- Power Consumption
- RPM
- Machine Status

---

# 📸 Dashboard

Power BI dashboard is currently under development.

It will include:

- Factory Overview
- Machine Health Dashboard
- Manufacturing KPI Cards
- Machine State Distribution
- Fault Analysis
- Interactive Filters
- Trend Analysis

---

# 🎯 Learning Outcomes

This project demonstrates practical experience in:

- Python Programming
- SQL Query Development
- MySQL Database Management
- Object-Oriented Programming
- Manufacturing Analytics
- Industry 4.0 Concepts
- Digital Factory Monitoring
- Data Visualization
- Git & GitHub

---

# 🔮 Future Improvements

- Power BI Interactive Dashboard
- Predictive Maintenance using Machine Learning
- Live Sensor Data Streaming
- MQTT Integration
- REST API
- Docker Deployment
- Real-Time Alerts
- Cloud Database Integration

---

# 👨‍💻 Author

**Ravi Kiran Kosuri**

Master's Student – Mechatronics & Cyber-Physical Systems

Technische Hochschule Deggendorf

Interested in:

- Industry 4.0
- Smart Manufacturing
- Digital Factory
- Manufacturing IT
- Predictive Maintenance
- Data Analytics

---

## ⭐ If you found this project interesting, consider giving it a star!