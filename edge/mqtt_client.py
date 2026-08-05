import json
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "lungcancer/predictions"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

def send_prediction(device_id, filename, result, confidence):
    data = {
        "device_id": device_id,
        "filename": filename,
        "result": result,
        "confidence": float(confidence),
        "timestamp": str(datetime.now())
    }

    client.publish(TOPIC, json.dumps(data))
    print("Sent to cloud:", data)
