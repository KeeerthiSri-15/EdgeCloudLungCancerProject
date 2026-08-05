# Lung Cancer Edge-to-Cloud AI Deployment (Complete Project)

This is a complete runnable Edge-to-Cloud demo project for **Lung Cancer Prediction**.

## What this project does
- Trains a CNN model (MobileNetV2 transfer learning) on your dataset (cloud side)
- Converts it to **TFLite**
- Runs inference on the **Edge device** using Flask API
- Sends predictions to **Cloud** using MQTT
- Cloud stores predictions in **SQLite DB**
- Includes a simple OTA updater (downloads updated model periodically)

> NOTE: This is a working academic project template.  
> For real medical CT scans, you should use proper datasets (LIDC-IDRI) and medical preprocessing.

---

# Folder Structure
```
LungCancerEdgeCloudProject/
│
├── cloud/
│   ├── train_model.py
│   ├── convert_to_tflite.py
│   ├── mqtt_cloud_receiver.py
│   ├── cloud_db.py
│   ├── requirements.txt
│   └── model_versions/
│       └── model_v1.tflite   (generated)
│
├── edge/
│   ├── app.py
│   ├── predict.py
│   ├── mqtt_client.py
│   ├── device_health.py
│   ├── ota_updater.py
│   ├── requirements.txt
│   ├── model/
│   │   └── model.tflite      (copy from cloud/model_versions)
│   └── uploads/
│
└── dataset/
    ├── train/
    │   ├── cancer/
    │   └── normal/
    └── test/
        ├── cancer/
        └── normal/
```

---

# Step-by-Step Run Instructions (VS Code)

## 1) Open this project folder in VS Code

## 2) Create dataset folders
Put your images like this:

dataset/train/cancer/
dataset/train/normal/
dataset/test/cancer/
dataset/test/normal/

Images can be JPG/PNG.

---

# CLOUD SIDE RUN

## 3) Create venv (recommended)
Open terminal:

### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac
```bash
python3 -m venv venv
source venv/bin/activate
```

## 4) Install cloud requirements
```bash
pip install -r cloud/requirements.txt
```

## 5) Train model
```bash
python cloud/train_model.py
```

This creates:
- `lung_cancer_model.h5`

## 6) Convert model to TFLite
```bash
python cloud/convert_to_tflite.py
```

This creates:
- `cloud/model_versions/model_v1.tflite`

---

# EDGE SIDE RUN

## 7) Install edge requirements
```bash
pip install -r edge/requirements.txt
```

## 8) Copy model to edge folder
Copy:
```
cloud/model_versions/model_v1.tflite
```

Paste as:
```
edge/model/model.tflite
```

---

# RUN CLOUD MQTT RECEIVER

## 9) Start cloud receiver
```bash
python cloud/mqtt_cloud_receiver.py
```

Keep this terminal running.

---

# RUN EDGE FLASK API

## 10) Start edge API
Open new terminal:
```bash
python edge/app.py
```

---

# TEST

## 11) Test prediction using CURL
```bash
curl -X POST -F "file=@test.jpg" http://127.0.0.1:5000/predict
```

Response:
```json
{
  "device_id": "EDGE_DEVICE_01",
  "filename": "test.jpg",
  "result": "Cancer Detected",
  "confidence": 0.82
}
```

---

# CHECK CLOUD DATABASE

A file is created:
```
cloud/cloud_predictions.db
```

You can open it using DB Browser for SQLite.

---

# OTA UPDATER (Optional)

If you host your model in a URL (GitHub raw link), run:
```bash
python edge/ota_updater.py
```

---

# MQTT Broker
This project uses public broker:
- broker.hivemq.com

Topic:
- lungcancer/predictions

You can change these in:
- `edge/mqtt_client.py`
- `cloud/mqtt_cloud_receiver.py`

---

# Notes
- This is a complete working template.
- For real CT scan pipelines, add DICOM preprocessing using `pydicom`.
