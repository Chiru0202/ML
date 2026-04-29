import numpy as np
from tensorflow.keras.models import load_model
from ml_models.training.preprocess import preprocess_image
from ml_models.config.config import MODEL_PATH, CLASS_NAMES

# Load model once
model = load_model(MODEL_PATH)

def predict_xray(image_path):
    img = preprocess_image(image_path)

    pred = model.predict(img)[0][0]

    if pred > 0.5:
        label = CLASS_NAMES[1]
        confidence = float(pred)
    else:
        label = CLASS_NAMES[0]
        confidence = float(1 - pred)

    return {
        "prediction": label,
        "confidence": round(confidence, 3)
    }