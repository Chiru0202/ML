from flask import Blueprint, request, send_file
from backend.utils.report import generate_report

report_bp = Blueprint('report', __name__)

@report_bp.route('/download-report', methods=['POST'])
def download_report():
    data = request.json
    file_path = generate_report(data)
    return send_file(file_path, as_attachment=True)