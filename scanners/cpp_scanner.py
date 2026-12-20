
import re

def scan_cpp_code(code):

    vulnerabilities = []
    lines = code.split("\n")

    for line_number, line in enumerate(lines, start=1):

        # Check for gets()
        if re.search(r'\bgets\s*\(', line):
            vulnerabilities.append({
                "line": line_number,
                "issue": "Unsafe gets() Function",
                "severity": "High",
                "description": "gets() does not check input length and can cause buffer overflow."
            })

        # Check for strcpy()
        if re.search(r'\bstrcpy\s*\(', line):
            vulnerabilities.append({
                "line": line_number,
                "issue": "Unsafe strcpy() Function",
                "severity": "High",
                "description": "strcpy() may overflow the destination buffer."
            })

        # Check for hardcoded password
        if re.search(
            r'\bpassword\b\s*(?:\[[^\]]*\])?\s*=\s*["\']',
            line,
            re.IGNORECASE
        ):
            vulnerabilities.append({
                "line": line_number,
                "issue": "Hardcoded Password",
                "severity": "High",
                "description": "Password is directly written in the source code."
            })

    return vulnerabilities
