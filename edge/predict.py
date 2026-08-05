import numpy as np
import cv2

# Windows uses full tensorflow, Raspberry Pi uses tflite-runtime
try:
    import tflite_runtime.interpreter as tflite
except ImportError:
    import tensorflow.lite as tflite

MODEL_PATH = "edge/model/model.tflite"
IMG_SIZE = 224

interpreter = tflite.Interpreter(model_path=MODEL_PATH)
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

def predict_image(image_path):
    img = cv2.imread(image_path)

    if img is None:
        return "Invalid Image", 0.0

    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img.astype(np.float32) / 255.0
    img = np.expand_dims(img, axis=0)

    interpreter.set_tensor(input_details[0]['index'], img)
    interpreter.invoke()

    output = interpreter.get_tensor(output_details[0]['index'])[0][0]
    confidence = float(output)

    if confidence > 0.5:
        return "Cancer Detected", confidence
    else:
        return "Normal", 1 - confidence
