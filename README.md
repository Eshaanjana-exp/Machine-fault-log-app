# Industrial Machine Monitoring and Fault Log Application

A Python-based industrial machine monitoring prototype that simulates machine sensor readings, detects abnormal operating conditions, maintains fault records, and visualizes machine parameters through an interactive web dashboard.

## Project Overview

The application monitors four machine parameters:

- Temperature (°C)
- Vibration (mm/s)
- Motor Speed (RPM)
- Current (A)

It uses configurable threshold-based fault detection to identify abnormal machine conditions and records detected faults in an SQLite database.

## Features

- Simulated industrial machine sensor data.
- Flask-based REST API for sensor data ingestion.
- Automated fault detection for overheating, excessive vibration, abnormal current and RPM deviations.
- SQLite database for sensor readings and fault history.
- Interactive web dashboard with real-time sensor charts.
- Fault severity classification and active/resolved status tracking.

## System Architecture

```text
Machine Data Simulator
        |
        v
   HTTP / JSON
        |
        v
   Flask Backend
        |
        v
  Fault Detection
        |
        v
    SQLite DB
        |
        v
 Web Dashboard
        |
        v
   Chart.js
```

## Technology Stack

- Programming: Python, JavaScript
- Backend: Flask, REST APIs
- Database: SQLite
- Frontend: HTML, CSS
- Visualization: Chart.js
- Communication: HTTP, JSON

## Project Structure

```text
Industrial_Machine_Monitor/
├── app.py
├── simulator.py
├── requirements.txt
├── templates/
│   └── dashboard.html
├── static/
│   ├── style.css
│   └── script.js
└── database/
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Eshaanjana-exp
cd Industrial_Machine_Monitor
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Flask application

```bash
python app.py
```

### 5. Start the machine simulator

Open another terminal and run:

```bash
python simulator.py
```

### 6. Open the dashboard

Visit:

http://127.0.0.1:5000/

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /api/ingest | POST | Receive machine sensor readings |
| /api/readings | GET | Retrieve sensor readings |
| /api/faults | GET | Retrieve fault history |

## Fault Detection

The system uses configurable thresholds to identify abnormal machine conditions:

- High Temperature
- High Vibration
- High Current
- Abnormal RPM

The thresholds are demonstration values and should be calibrated according to actual machine specifications before real-world deployment.

## Current Implementation

The present version uses simulated machine sensor data for testing the backend, fault detection and dashboard functionality.

Hardware integration with ESP32 and physical sensors is a potential future extension.

## Future Enhancements

- ESP32-based real-time sensor integration.
- Machine connectivity and offline detection.
- Technician acknowledgement and maintenance records.
- Advanced machine health analysis.
- Predictive maintenance analytics.

## Author
Eshaanjana S

Electronics and Communication Engineering

**Project Domain:** Industrial IoT | Embedded Systems | Machine Condition Monitoring
