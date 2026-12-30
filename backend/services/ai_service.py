import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=True)

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


def review_code(code):

    if not isinstance(code, str) or not code.strip():
        raise ValueError("Python code cannot be empty")

    # Free Mock AI Mode
    if os.getenv("AI_MOCK_MODE", "true").lower() == "true":

        return {
            "mode": "mock",
            "summary": "Mock code review completed successfully.",
            "issues": [
                {
                    "severity": "High",
                    "issue": "Possible division by zero",
                    "explanation": "The code may divide a number by zero.",
                    "suggestion": "Check whether the divisor is zero before division."
                }
            ],
            "recommendations": [
                "Add input validation.",
                "Handle ZeroDivisionError.",
                "Add appropriate documentation."
            ]
        }

    if client is None:
        raise ValueError("OpenAI API key is not configured")

    prompt = f"""
You are an expert Python code reviewer.

Identify bugs, code quality issues, performance problems,
security risks and refactoring suggestions.

Python Code:
{code}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return {
        "mode": "openai",
        "review": response.output_text
    }
