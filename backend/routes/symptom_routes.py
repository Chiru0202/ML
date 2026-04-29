from flask import Blueprint, request, jsonify
from ml_models.patient_prediction.predict_symptom import predict_disease

symptom_bp = Blueprint('symptom', __name__)

@symptom_bp.route('/predict-symptoms', methods=['POST'])
def predict_symptoms():
    data = request.json
    result = predict_disease(data)
    return jsonify(result)