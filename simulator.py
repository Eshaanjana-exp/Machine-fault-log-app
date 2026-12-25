
import requests
import random
import time

API_URL = "http://127.0.0.1:5000/api/ingest"

machine_id = "M001"

temperature = 45
vibration = 2.0
rpm = 1450
current = 3.0

while True:

    # Generate normal sensor variations
    temperature += random.uniform(-2, 2)
    vibration += random.uniform(-0.3, 0.3)
    current += random.uniform(-0.2, 0.2)

    temperature = max(25, min(temperature, 95))
    vibration = max(0.5, min(vibration, 8))
    current = max(1, min(current, 7))

    rpm = random.randint(1300, 1600)

    # Occasionally simulate a fault
    event = random.random()

    if event < 0.10:
        temperature = 90
        print("SIMULATING OVERHEATING!")

    elif event < 0.20:
        vibration = 7.0
        print("SIMULATING HIGH VIBRATION!")

    elif event < 0.30:
        current = 6.5
        print("SIMULATING HIGH CURRENT!")

    data = {
        "machine_id": machine_id,
        "temperature": round(temperature, 2),
        "vibration": round(vibration, 2),
        "rpm": rpm,
        "current": round(current, 2)
    }

    try:
        response = requests.post(
            API_URL,
            json=data,
            timeout=5
        )

        print("Sent:", data)
        print("Server:", response.json())

    except requests.RequestException as error:
        print("Connection error:", error)

    time.sleep(2)
