
from flask_cors import CORS
from flask import Flask, jsonify, request

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scanners.cpp_scanner import scan_cpp_code
from scanners.python_scanner import scan_python_code, check_python_syntax
from scanners.c_scanner import scan_c_code
from scanners.syntax_checker import check_syntax

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to SecureCode!",
        "status": "Backend is running"
    })


@app.route("/scan/python", methods=["POST"])
def scan_python():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    vulnerabilities = scan_python_code(code)
    syntax_errors = check_python_syntax(code)

    return jsonify({
        "total_vulnerabilities": len(vulnerabilities),
        "vulnerabilities": vulnerabilities,
        "total_syntax_errors": len(syntax_errors),
        "syntax_errors": syntax_errors
    })


@app.route("/scan/cpp", methods=["POST"])
def scan_cpp():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    vulnerabilities = scan_cpp_code(code)
    syntax_errors = check_syntax(code, "cpp")

    return jsonify({
        "total_vulnerabilities": len(vulnerabilities),
        "vulnerabilities": vulnerabilities,
        "total_syntax_errors": len(syntax_errors),
        "syntax_errors": syntax_errors
    })


@app.route("/scan/c", methods=["POST"])
def scan_c():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "No code provided"}), 400

    code = data["code"]

    vulnerabilities = scan_c_code(code)
    syntax_errors = check_syntax(code, "c")

    return jsonify({
        "total_vulnerabilities": len(vulnerabilities),
        "vulnerabilities": vulnerabilities,
        "total_syntax_errors": len(syntax_errors),
        "syntax_errors": syntax_errors
    })


if __name__ == "__main__":
    app.run(debug=True)
