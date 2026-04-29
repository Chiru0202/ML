import os
from ml_models.inference.predict import predict_xray

def predict_xray_service(file):
    filepath = "temp.jpg"
    file.save(filepath)

    result = predict_xray(filepath)

    os.remove(filepath)
    return result