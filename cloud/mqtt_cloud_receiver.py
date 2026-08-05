import json
import paho.mqtt.client as mqtt
from cloud.cloud_db import init_db, insert_prediction

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "lungcancer/predictions"

init_db()

def on_connect(client, userdata, flags, rc):
    print("Cloud Connected to MQTT Broker")
    client.subscribe(TOPIC)
    print("Subscribed to:", TOPIC)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        device_id = data.get("device_id", "UNKNOWN")
        filename = data.get("filename", "UNKNOWN")
        result = data.get("result", "UNKNOWN")
        confidence = float(data.get("confidence", 0))
        timestamp = data.get("timestamp", "UNKNOWN")

        print("Prediction received:", data)

        insert_prediction(device_id, filename, result, confidence, timestamp)
        print("Stored in cloud DB")

    except Exception as e:
        print("Error:", e)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
