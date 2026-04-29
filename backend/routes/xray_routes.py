from flask import Blueprint, request, jsonify
from backend.services.xray_service import predict_xray_service

xray_bp = Blueprint('xray', __name__)

@xray_bp.route('/predict-xray', methods=['POST'])
def predict_xray():
    file = request.files['file']
    result = predict_xray_service(file)
    return jsonify(result)