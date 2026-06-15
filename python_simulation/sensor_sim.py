import random
import time
import pandas as pd
from datetime import datetime

data = []

while True:
    soil_moisture = random.randint(10, 100)
    temperature = random.randint(20, 45)
    humidity = random.randint(30, 90)
    light = random.randint(100, 1000)
    water_level = random.randint(0, 100)

    pump = "OFF"
    alert = "NORMAL"

    if soil_moisture < 30:
        pump = "ON"
        alert = "SOIL DRY"

    if temperature > 40:
        alert = "HIGH TEMPERATURE"

    row = {
        "time": datetime.now(),
        "soil_moisture": soil_moisture,
        "temperature": temperature,
        "humidity": humidity,
        "light": light,
        "water_level": water_level,
        "pump": pump,
        "alert": alert
    }

    data.append(row)

    df = pd.DataFrame(data)
    df.to_csv("data/sensor_data.csv", index=False)

    print(row)

    time.sleep(3)