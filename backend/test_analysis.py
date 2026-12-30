
from services.analysis_service import analyze_code

sample_code = """
import os

def calculate_total(price, quantity):
    password = "admin123"
    total = price * quantity
    return total

print(calculate_total(100, 5))
"""

try:
    result = analyze_code(sample_code)

    print("ANALYSIS SUCCESS:", result["success"])

    print("\n--- PYLINT RESULTS ---")
    print(result["pylint"])

    print("\n--- BANDIT RESULTS ---")
    print(result["bandit"])

    print("\n--- RADON RESULTS ---")
    print(result["radon"])

except Exception as error:
    print("ANALYSIS FAILED:", error)
