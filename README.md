# EdgeCloudLungCancerProject
Edge to cloud AI deployment framework for Lung Cancer prediction System
# 🫁 Edge Cloud-Based Lung Cancer Detection Using AI

## 📌 Project Overview

This project presents an AI-powered Edge-Cloud architecture for lung cancer detection using medical CT scan images. The system leverages deep learning to classify lung images as **Normal** or **Cancerous**. Predictions are performed on an edge device using a TensorFlow Lite model, while cloud services handle data storage, monitoring, and communication.

---

## 🚀 Features

- 🔍 AI-based lung cancer detection from CT scan images
- ⚡ Edge computing using TensorFlow Lite
- ☁️ Cloud integration for monitoring and data management
- 📡 MQTT communication between Edge and Cloud
- 📊 Prediction confidence scores
- 📁 Image upload and classification
- 🔄 OTA (Over-the-Air) update support
- 💻 Simple web interface

---

## 🛠️ Tech Stack

### Programming Languages
- Python

### Machine Learning
- TensorFlow
- TensorFlow Lite
- NumPy
- OpenCV

### Edge Computing
- TensorFlow Lite
- Flask

### Cloud Technologies
- MQTT
- SQLite
- Python

### Tools
- VS Code
- Git
- GitHub

---

## 📂 Project Structure

```
EdgeCloudLungCancerProject/
│
├── cloud/
│   ├── train_model.py
│   ├── mqtt_cloud_receiver.py
│   ├── cloud_db.py
│   └── convert_to_tflite.py
│
├── edge/
│   ├── app.py
│   ├── predict.py
│   ├── mqtt_client.py
│   ├── ota_updater.py
│   ├── uploads/
│   └── model/
│
├── dataset/
├── test_images/
├── lung_cancer_model.h5
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/KeeerthiSri-15/EdgeCloudLungCancerProject.git
```

### Move into the Project

```bash
cd EdgeCloudLungCancerProject
```

### Install Dependencies

```bash
pip install -r edge/requirements.txt
pip install -r cloud/requirements.txt
```

---

## ▶️ Run the Edge Application

```bash
cd edge
python app.py
```

---

## ☁️ Run the Cloud Server

```bash
cd cloud
python mqtt_cloud_receiver.py
```

---

## 🧠 Machine Learning Model

- Model Type: CNN (Convolutional Neural Network)
- Framework: TensorFlow
- Deployment Model: TensorFlow Lite (.tflite)
- Classification:
  - Normal
  - Cancer

---

## 📊 Workflow

1. User uploads a CT scan image.
2. Edge device preprocesses the image.
3. TensorFlow Lite predicts Normal/Cancer.
4. Prediction is sent to the cloud via MQTT.
5. Cloud stores and manages prediction data.
6. Result is displayed to the user.

---

## 📸 Screenshots

<img width="1919" height="947" alt="Screenshot 2026-02-08 223542" src="https://github.com/user-attachments/assets/43ce3d23-f642-4f02-988b-f34db6555bc3" />


Example:

- Home Page
- Image Upload Page
- Prediction Result
- Cloud Dashboard

---

## 📈 Future Enhancements

- Multi-class lung disease detection
- Real-time IoT monitoring
- AWS Cloud deployment
- Docker containerization
- User authentication
- REST API integration

---

## 👩‍💻 Author

**Suraboina Keerthi Sri**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/KeeerthiSri-15

---

## ⭐ Acknowledgements

- TensorFlow
- TensorFlow Lite
- Flask
- MQTT
- GitHub
- Open Source Community

---

## 📜 License

This project is developed for academic and educational purposes.
