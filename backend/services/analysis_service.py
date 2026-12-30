import sys
import ast
import json
import subprocess
import tempfile
from pathlib import Path


def run_analysis_tool(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        return {
            "output": result.stdout,
            "error": result.stderr,
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired:
        return {
            "output": "",
            "error": "Analysis timed out",
            "return_code": -1
        }


def analyze_code(code):
    if not isinstance(code, str) or not code.strip():
        raise ValueError("Python code cannot be empty")

    # Validate Python syntax
    try:
        ast.parse(code)
    except SyntaxError as error:
        return {
            "success": False,
            "syntax_error": str(error)
        }

    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / "submitted_code.py"
        file_path.write_text(code, encoding="utf-8")

       
        pylint_result = run_analysis_tool([
            sys.executable,
            "-m", "pylint",
            "--output-format=json",
            str(file_path)
        ])

        bandit_result = run_analysis_tool([
            sys.executable,
            "-m", "bandit",
            "-f", "json",
            str(file_path)
        ])

        radon_result = run_analysis_tool([
            sys.executable,
            "-m", "radon",
            "cc",
            "-j",
            str(file_path)
        ])


        try:
            pylint_data = json.loads(pylint_result["output"] or "[]")
        except json.JSONDecodeError:
            pylint_data = []

        try:
            bandit_data = json.loads(bandit_result["output"] or "{}")
        except json.JSONDecodeError:
            bandit_data = {}

        try:
            radon_data = json.loads(radon_result["output"] or "{}")
        except json.JSONDecodeError:
            radon_data = {}

        return {
            "success": True,
            "pylint": {
                "issues": pylint_data,
                "error": pylint_result["error"]
            },
            "bandit": {
                "issues": bandit_data.get("results", []),
                "error": bandit_result["error"]
            },
            "radon": radon_data
        }
