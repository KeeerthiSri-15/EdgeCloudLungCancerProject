import requests
import time
import os

# Put your model file URL here (example GitHub raw link)
MODEL_URL = "https://example.com/model.tflite"

LOCAL_MODEL_PATH = "edge/model/model.tflite"

def update_model():
    print("Checking for model update...")
    try:
        r = requests.get(MODEL_URL, timeout=10)

        if r.status_code == 200:
            os.makedirs("edge/model", exist_ok=True)
            with open(LOCAL_MODEL_PATH, "wb") as f:
                f.write(r.content)
            print("Model updated successfully!")
        else:
            print("No update. Status code:", r.status_code)

    except Exception as e:
        print("OTA Update Error:", e)

while True:
    update_model()
    time.sleep(60)
