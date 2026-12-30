from services.ai_service import review_code

sample_code = """
def divide(a, b):
    return a / b

print(divide(10, 0))
"""

try:
    result = review_code(sample_code)

    print("\n--- AI CODE REVIEW ---")
    print(result)

except Exception as error:
    print("AI REVIEW FAILED:", error)