# backend/services/combined_service.py

from ml_models.inference.predict import predict_xray
from ml_models.patient_prediction.predict_symptom import predict_disease
from ml_models.inference.gradcam import generate_gradcam
import os


def combined_prediction(file, patient_data):
    try:
        # Save image temporarily
        filepath = "temp.jpg"
        file.save(filepath)

        # 🔥 1. X-ray prediction
        xray_result = predict_xray(filepath)

        # 🔥 2. Grad-CAM (must be BEFORE deleting file)
        gradcam_image = generate_gradcam(filepath)

        # 🔥 3. Delete temp file AFTER use
        os.remove(filepath)

        # 🔥 4. Symptom prediction
        symptom_result = predict_disease(patient_data)

        # 🔥 5. Final decision logic
        if xray_result["prediction"] == "PNEUMONIA" and symptom_result["severity"] == "🔴 Critical":
            final = "🚨 Immediate Medical Attention Required"
        elif symptom_result["severity"] == "🟡 Moderate":
            final = "⚠️ Monitor Patient"
        else:
            final = "✅ Stable"

        return {
            "xray_result": xray_result,
            "symptom_result": symptom_result,
            "final_decision": final,
            "gradcam_image": gradcam_image
        }

    except Exception as e:
        return {"error": str(e)}