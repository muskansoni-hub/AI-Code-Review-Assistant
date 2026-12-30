
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from extensions import db
from models.project import Project
from models.review import Review
from models.review_finding import ReviewFinding
from services.analysis_service import analyze_code

analysis_bp = Blueprint("analysis", __name__)


@analysis_bp.route("/analyze", methods=["POST"])
@jwt_required()
def analyze():

    data = request.get_json(silent=True) or {}
    code = data.get("code")

    if not isinstance(code, str) or not code.strip():
        return jsonify({
            "message": "Python code is required"
        }), 400

    try:
        result = analyze_code(code)

        if not result.get("success"):
            return jsonify(result), 400

        user_id = int(get_jwt_identity())

        project = Project(
            user_id=user_id,
            project_name="Code Analysis",
            upload_type="paste"
        )

        db.session.add(project)
        db.session.flush()

        review = Review(
            project_id=project.id,
            summary="Static code analysis completed."
        )

        db.session.add(review)
        db.session.flush()

        findings = []

        for issue in result["pylint"]["issues"]:
            findings.append(ReviewFinding(
                review_id=review.id,
                severity=str(issue.get("type", "Info")),
                issue=str(issue.get("message", "Code quality issue")),
                explanation=str(issue.get("symbol", "")),
                suggestion="Review and improve this code.",
                file_name="submitted_code.py",
                line_number=issue.get("line")
            ))

        for issue in result["bandit"]["issues"]:
            findings.append(ReviewFinding(
                review_id=review.id,
                severity=str(issue.get("issue_severity", "Info")),
                issue=str(issue.get("issue_text", "Security issue")),
                explanation=str(issue.get("test_id", "")),
                suggestion="Review this security issue.",
                file_name="submitted_code.py",
                line_number=issue.get("line_number")
            ))

        db.session.add_all(findings)
        db.session.commit()

        result["history_id"] = review.id

        return jsonify(result), 200

    except ValueError as error:
        db.session.rollback()
        return jsonify({"message": str(error)}), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "message": "Code analysis failed"
        }), 500


@analysis_bp.route("/history", methods=["GET"])
@jwt_required()
def review_history():

    user_id = int(get_jwt_identity())

    reviews = (
        Review.query
        .join(Project, Review.project_id == Project.id)
        .filter(Project.user_id == user_id)
        .order_by(Review.created_at.desc())
        .all()
    )

    history = []

    for review in reviews:
        project = db.session.get(Project, review.project_id)

        history.append({
            "review_id": review.id,
            "project_name": project.project_name,
            "summary": review.summary,
            "review_score": review.review_score,
            "created_at": review.created_at.isoformat(),
            "findings": [
                {
                    "severity": finding.severity,
                    "issue": finding.issue,
                    "explanation": finding.explanation,
                    "suggestion": finding.suggestion,
                    "line_number": finding.line_number
                }
                for finding in ReviewFinding.query.filter_by(
                    review_id=review.id
                ).all()
            ]
        })

    return jsonify({
        "success": True,
        "history": history
    }), 200
