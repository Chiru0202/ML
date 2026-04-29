# backend/services/symptom_service.py

from ml_models.patient_prediction.predict_symptom import predict_disease


def predict_symptom_service(data):
    """
    Service layer for symptom-based disease prediction.

    Parameters:
    ----------
    data : dict
        Expected keys:
        - fever (0 or 1)
        - cough (0 or 1)
        - chest_pain (0 or 1)
        - bp (int)
        - sugar (int)
        - cholesterol (int)

    Returns:
    -------
    dict:
        {
            "disease": str,
            "risk_score": float,
            "severity": str
        }
    """

    try:
        # Validate required fields
        required_fields = [
            "fever",
            "cough",
            "chest_pain",
            "bp",
            "sugar",
            "cholesterol"
        ]

        for field in required_fields:
            if field not in data:
                return {"error": f"Missing field: {field}"}

        # Convert values to correct types
        processed_data = {
            "fever": int(data["fever"]),
            "cough": int(data["cough"]),
            "chest_pain": int(data["chest_pain"]),
            "bp": float(data["bp"]),
            "sugar": float(data["sugar"]),
            "cholesterol": float(data["cholesterol"]),
        }

        # Call ML model
        result = predict_disease(processed_data)

        return result

    except ValueError:
        return {"error": "Invalid input type. Ensure all values are numeric."}

    except Exception as e:
        return {"error": str(e)}