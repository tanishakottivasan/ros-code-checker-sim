from flask import Flask, request, jsonify
import subprocess
import os
import json

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHECKER_DIR = os.path.join(BASE_DIR, "../checker")
SIM_DIR = os.path.join(BASE_DIR, "../sim")

@app.route("/check", methods=["POST"])
def check_code():
    data = request.json
    pkg_path = data.get("path")

    if not pkg_path:
        return jsonify({"error": "No package path provided"}), 400

    result = subprocess.run(
        ["python3", "checker.py", pkg_path],
        cwd=CHECKER_DIR,
        capture_output=True,
        text=True
    )

    report_path = os.path.join(CHECKER_DIR, "report.json")
    if os.path.exists(report_path):
        with open(report_path) as f:
            report = json.load(f)
    else:
        report = {"error": "Report not generated"}

    return jsonify(report)


@app.route("/run_sim", methods=["POST"])
def run_sim():
    data = request.json
    pkg_path = data.get("path")

    if not pkg_path:
        return jsonify({"error": "No package path provided"}), 400

    result = subprocess.run(
        ["python3", "sim_runner.py", pkg_path],
        cwd=SIM_DIR,
        capture_output=True,
        text=True
    )

    report_path = os.path.join(SIM_DIR, "sim_report.json")
    if os.path.exists(report_path):
        with open(report_path) as f:
            report = json.load(f)
    else:
        report = {"error": "Simulation report not generated"}

    return jsonify(report)


if __name__ == "__main__":
    app.run(debug=True)
