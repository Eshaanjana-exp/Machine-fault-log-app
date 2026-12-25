
from flask import Flask, request, jsonify, render_template
import sqlite3
import os
from datetime import datetime, timezone

app = Flask(__name__)

DB_PATH = "database/machine.db"

# Demo fault thresholds
LIMITS = {
    "temperature": 80,
    "vibration": 4.5,
    "current": 5.0,
    "rpm_min": 1200,
    "rpm_max": 1800
}


# --------------------------------
# DATABASE INITIALIZATION
# --------------------------------

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    os.makedirs("database", exist_ok=True)

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id TEXT,
            temperature REAL,
            vibration REAL,
            rpm REAL,
            current REAL,
            timestamp TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faults (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id TEXT,
            fault_type TEXT,
            description TEXT,
            severity TEXT,
            status TEXT DEFAULT 'ACTIVE',
            created_at TEXT,
            resolved_at TEXT
        )
    """)

    conn.commit()
    conn.close()


# --------------------------------
# FAULT DETECTION
# --------------------------------

def detect_faults(data):

    faults = []

    if data["temperature"] > LIMITS["temperature"]:
        faults.append((
            "HIGH_TEMPERATURE",
            "Machine overheating",
            "HIGH"
        ))

    if data["vibration"] > LIMITS["vibration"]:
        faults.append((
            "HIGH_VIBRATION",
            "Abnormal machine vibration",
            "HIGH"
        ))

    if data["current"] > LIMITS["current"]:
        faults.append((
            "HIGH_CURRENT",
            "Excessive motor current",
            "MEDIUM"
        ))

    if not (LIMITS["rpm_min"] <= data["rpm"] <= LIMITS["rpm_max"]):
        faults.append((
            "ABNORMAL_RPM",
            "Motor speed outside configured range",
            "MEDIUM"
        ))

    return faults


# --------------------------------
# SAVE FAULTS AND RESOLVE CLEARED
# --------------------------------

def update_faults(machine_id, detected_faults):

    conn = get_db()
    cursor = conn.cursor()

    active_types = [f[0] for f in detected_faults]

    # Get currently active faults
    cursor.execute("""
        SELECT id, fault_type
        FROM faults
        WHERE machine_id = ? AND status = 'ACTIVE'
    """, (machine_id,))

    active_records = cursor.fetchall()

    existing_types = {row["fault_type"] for row in active_records}

    now = datetime.now(timezone.utc).isoformat()

    # Insert only newly detected faults
    for fault_type, description, severity in detected_faults:

        if fault_type not in existing_types:

            cursor.execute("""
                INSERT INTO faults
                (machine_id, fault_type, description,
                 severity, status, created_at)
                VALUES (?, ?, ?, ?, 'ACTIVE', ?)
            """, (
                machine_id,
                fault_type,
                description,
                severity,
                now
            ))

    # Resolve faults that are no longer detected
    for row in active_records:

        if row["fault_type"] not in active_types:

            cursor.execute("""
                UPDATE faults
                SET status = 'RESOLVED',
                    resolved_at = ?
                WHERE id = ?
            """, (now, row["id"]))

    conn.commit()
    conn.close()


# --------------------------------
# API: RECEIVE MACHINE DATA
# --------------------------------

@app.route("/api/ingest", methods=["POST"])
def ingest_data():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    required = [
        "machine_id",
        "temperature",
        "vibration",
        "rpm",
        "current"
    ]

    if not all(key in data for key in required):
        return jsonify({"error": "Missing sensor fields"}), 400

    try:
        machine_id = str(data["machine_id"]).strip()

        if not machine_id or len(machine_id) > 50:
            raise ValueError("Invalid machine ID")

        values = {
            key: float(data[key])
            for key in required[1:]
        }

        if not all(
            __import__("math").isfinite(v)
            for v in values.values()
        ):
            raise ValueError("Sensor values must be finite")

        if any(v < 0 for v in values.values()):
            raise ValueError("Sensor values cannot be negative")

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid sensor values"}), 400

    timestamp = datetime.now(timezone.utc).isoformat()

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO readings
        (machine_id, temperature, vibration,
         rpm, current, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        machine_id,
        values["temperature"],
        values["vibration"],
        values["rpm"],
        values["current"],
        timestamp
    ))

    conn.commit()
    conn.close()

    faults = detect_faults(values)

    update_faults(machine_id, faults)

    return jsonify({
        "message": "Data received successfully",
        "machine_id": machine_id,
        "faults_detected": len(faults),
        "fault_details": [
            {
                "type": f[0],
                "description": f[1],
                "severity": f[2]
            }
            for f in faults
        ]
    }), 201


# --------------------------------
# API: GET LATEST MACHINE READINGS
# --------------------------------

@app.route("/api/readings", methods=["GET"])
def get_readings():

    conn = get_db()

    rows = conn.execute("""
        SELECT * FROM readings
        ORDER BY id DESC
        LIMIT 50
    """).fetchall()

    conn.close()

    return jsonify([dict(row) for row in rows])


# --------------------------------
# API: GET FAULT HISTORY
# --------------------------------

@app.route("/api/faults", methods=["GET"])
def get_faults():

    conn = get_db()

    rows = conn.execute("""
        SELECT * FROM faults
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return jsonify([dict(row) for row in rows])


# --------------------------------
# HOME
# --------------------------------

@app.route("/")
def home():
    return render_template("dashboard.html")


if __name__ == "__main__":

    init_db()

    app.run(debug=True)
