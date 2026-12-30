
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from services.ai_service import review_code

ai_bp = Blueprint("ai", __name__)


@ai_bp.route("/ai/review", methods=["POST"])
@jwt_required()
def ai_review():

    data = request.get_json(silent=True) or {}
    code = data.get("code")

    if not isinstance(code, str) or not code.strip():
        return jsonify({"message": "Python code is required"}), 400

    try:
        result = review_code(code)
        return jsonify(result), 200

    except ValueError as error:
        return jsonify({"message": str(error)}), 400

    except Exception:
        return jsonify({"message": "AI code review failed"}), 500
