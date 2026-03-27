import time
import random
from influxdb import InfluxDBClient

# Підключення до бази даних
client = InfluxDBClient(host='localhost', port=8086)

# Створюємо базу даних для теплиці
try:
    client.create_database('greenhouse_data')
except:
    pass
client.switch_database('greenhouse_data')

def edge_ai_watering_decision(soil_moisture):
    """Локальний AI для розумної теплиці (прийняття рішення про полив)"""
    if soil_moisture < 30: return "CRITICAL_DRY -> УВІМКНУТИ ПОЛИВ"
    elif soil_moisture < 60: return "OPTIMAL -> Норма"
    else: return "WET -> ПОЛИВ ЗАБОРОНЕНО"

print("Запуск Edge-емулятора теплиці... Збір даних розпочато.")

while True:
    temp = round(random.uniform(18.0, 32.0), 1)
    soil_moisture = round(random.uniform(10.0, 85.0), 1) # Вологість ґрунту в %
    
    status = edge_ai_watering_decision(soil_moisture)
    print(f"[СЕНСОР] Темп: {temp}°C | Вологість ґрунту: {soil_moisture}% -> AI: {status}")
    
    json_body = [{
        "measurement": "greenhouse_metrics",
        "tags": {"zone": "Tomato_Sector_1", "status": status},
        "fields": {"temperature": temp, "soil_moisture": soil_moisture}
    }]
    
    try:
        client.write_points(json_body)
    except Exception as e:
        print("Помилка відправки:", e)
        
    time.sleep(3)