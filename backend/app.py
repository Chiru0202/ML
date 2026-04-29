from flask import Flask
from backend.routes.xray_routes import xray_bp
from backend.routes.symptom_routes import symptom_bp
from backend.routes.combined_routes import combined_bp
from backend.routes.report_routes import report_bp
from flask_cors import CORS

app = Flask(__name__, static_folder="static")
CORS(app)
app.register_blueprint(combined_bp)
app.register_blueprint(xray_bp)
app.register_blueprint(symptom_bp)
app.register_blueprint(report_bp)
if __name__ == "__main__":
    app.run(debug=True)
@app.route('/')
def home():
    return "AI Healthcare API is running 🚀"