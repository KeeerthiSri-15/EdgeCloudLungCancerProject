from flask import Flask, request, jsonify
import os
from edge.predict import predict_image
from edge.mqtt_client import send_prediction
from edge.device_health import get_health

app = Flask(__name__)

UPLOAD_FOLDER = "edge/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

DEVICE_ID = "EDGE_DEVICE_01"

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Lung Cancer Edge AI API Running"})

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    filename = file.filename

    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    result, confidence = predict_image(file_path)

    send_prediction(DEVICE_ID, filename, result, confidence)

    return jsonify({
        "device_id": DEVICE_ID,
        "filename": filename,
        "result": result,
        "confidence": confidence
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify(get_health())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
