from flask_cors import CORS
from flask import Flask, jsonify, request

import sys
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS

# Access the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Import scanners AFTER setting the project path
from scanners.cpp_scanner import scan_cpp_code
from scanners.python_scanner import scan_python_code
from scanners.c_scanner import scan_c_code

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to SecureCode!",
        "status": "Backend is running"
    })


@app.route("/scan/python", methods=["POST"])
def scan_code():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    results = scan_python_code(code)

    return jsonify({
        "total_vulnerabilities": len(results),
        "vulnerabilities": results
    })

@app.route("/scan/cpp", methods=["POST"])
def scan_cpp():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    results = scan_cpp_code(code)

    return jsonify({
        "total_vulnerabilities": len(results),
        "vulnerabilities": results
    })


@app.route("/scan/c", methods=["POST"])
def scan_c():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    results = scan_c_code(code)

    return jsonify({
        "total_vulnerabilities": len(results),
        "vulnerabilities": results
    })


if __name__ == "__main__":
    app.run(debug=True)
