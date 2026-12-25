# Industrial Machine Monitoring and Fault Log Application

An Industrial IoT-based machine monitoring prototype developed using Python, Flask, SQLite and JavaScript. The application simulates industrial machine sensor readings, identifies abnormal operating conditions and maintains fault records through an interactive web dashboard.

## Project Overview

The system monitors four important machine parameters:

- Temperature (°C)
- Vibration (mm/s)
- Motor Speed (RPM)
- Current (A)

It processes incoming sensor data, detects abnormal operating conditions using configurable thresholds and stores machine readings and fault history in an SQLite database.

## Key Features

- Simulated industrial machine sensor data generation.
- Flask-based REST API for machine data acquisition.
- Automated threshold-based fault detection.
- Fault identification: High Temperature, High Vibration, High Current and Abnormal RPM.
- SQLite database for sensor readings and fault records.
- Interactive dashboard with real-time sensor graphs.
- Machine status indicators and fault severity classification.
- Active and resolved fault tracking.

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
  Fault Detection Engine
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

| Category | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Backend | Flask, REST APIs |
| Database | SQLite |
| Frontend | HTML, CSS |
| Visualization | Chart.js |
| Communication | HTTP, JSON |

## Dashboard Preview
<img width="1880" height="586" alt="Screenshot 2026-12-25 111628" src="https://github.com/user-attachments/assets/7865cde4-1e79-4d88-bf48-de39acf50381" />



## Installation and Execution

1. Clone or download this repository.
2. Install Python 3.10 or later.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the Flask backend:

```bash
python app.py
```

5. Open another terminal and start the simulator:

```bash
python simulator.py
```

6. Access the dashboard:

```text
http://127.0.0.1:5000/
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /api/ingest | POST | Receives machine sensor readings |
| /api/readings | GET | Retrieves sensor history |
| /api/faults | GET | Retrieves fault records |

## Fault Detection

The application detects abnormal machine conditions based on configured thresholds for temperature, vibration, current and RPM.

The current implementation uses simulated sensor readings for demonstrating the complete software workflow.

## Future Enhancements

- ESP32-based physical sensor integration.
- Machine connectivity and offline detection.
- Technician fault acknowledgement and maintenance records.
- Advanced machine health analysis.
- Predictive maintenance analytics.

## Project Domain

Industrial IoT | Machine Condition Monitoring | Embedded Systems | Fault Detection

**Author: Eshaanjana S** ECE Undergraduate Student
