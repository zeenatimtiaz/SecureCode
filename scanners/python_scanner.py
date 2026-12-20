
import re
import ast

def scan_python_code(code):

    vulnerabilities = []

    lines = code.split("\n")

    for line_number, line in enumerate(lines, start=1):

        # Check for eval()
        if "eval(" in line:
            vulnerabilities.append({
                "line": line_number,
                "issue": "Use of eval()",
                "severity": "High",
                "description": "eval() can execute unsafe code."
            })

        # Check for exec()
        if "exec(" in line:
            vulnerabilities.append({
                "line": line_number,
                "issue": "Use of exec()",
                "severity": "High",
                "description": "exec() can execute arbitrary code."
            })

        # Check for hardcoded passwords
        if re.search(r'password\s*=\s*["\']', line, re.IGNORECASE):
            vulnerabilities.append({
                "line": line_number,
                "issue": "Hardcoded Password",
                "severity": "High",
                "description": "Password is directly written in the code."
            })

    return vulnerabilities

def check_python_syntax(code):
    try:
        ast.parse(code)
        return []

    except SyntaxError as error:
        return [{
            "line": error.lineno,
            "issue": "Python Syntax Error",
            "severity": "Error",
            "description": error.msg
        }]