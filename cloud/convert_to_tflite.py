import tensorflow as tf
import os

os.makedirs("cloud/model_versions", exist_ok=True)

model = tf.keras.models.load_model("lung_cancer_model.h5")

converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]

tflite_model = converter.convert()

output_path = "cloud/model_versions/model_v1.tflite"
with open(output_path, "wb") as f:
    f.write(tflite_model)

print(f"Converted model saved as {output_path}")
