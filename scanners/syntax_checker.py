
import subprocess
import tempfile
import os


def check_syntax(code, language):

    compiler = "clang" if language == "c" else "clang++"
    extension = ".c" if language == "c" else ".cpp"

    temp_file = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=extension,
            delete=False
        ) as file:
            file.write(code)
            temp_file = file.name

        result = subprocess.run(
            [compiler, "-fsyntax-only", temp_file],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return []

        errors = []

        for line in result.stderr.splitlines():
            if "error:" in line:
                errors.append({
                    "line": None,
                    "issue": f"{language.upper()} Syntax Error",
                    "severity": "Error",
                    "description": line.strip()
                })

        return errors

    except FileNotFoundError:
        return [{
            "line": None,
            "issue": "Compiler Not Found",
            "severity": "Error",
            "description": f"{compiler} is not installed."
        }]

    except subprocess.TimeoutExpired:
        return [{
            "line": None,
            "issue": "Syntax Check Timeout",
            "severity": "Error",
            "description": "Syntax checking took too long."
        }]

    finally:
        if temp_file and os.path.exists(temp_file):
            os.remove(temp_file)
