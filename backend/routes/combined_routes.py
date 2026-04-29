# backend/routes/combined_routes.py

from flask import Blueprint, request, jsonify
from backend.services.combined_service import combined_prediction

combined_bp = Blueprint('combined', __name__)

@combined_bp.route('/predict-combined', methods=['POST'])
def predict_combined():
    file = request.files['file']

    # Get symptom data
    patient_data = request.form.to_dict()

    # Convert values to numbers
    for key in patient_data:
        try:
            patient_data[key] = float(patient_data[key])
        except:
            patient_data[key] = 0

    result = combined_prediction(file, patient_data)
    return jsonify(result)