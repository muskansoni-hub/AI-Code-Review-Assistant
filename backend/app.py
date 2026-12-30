from flask import Flask, jsonify
from flask_cors import CORS
from routes.analysis_routes import analysis_bp
from routes.ai_routes import ai_bp

from config import Config
from extensions import db, jwt
from routes.auth_routes import auth_bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)
    jwt.init_app(app)
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(analysis_bp, url_prefix="/api")
    app.register_blueprint(ai_bp, url_prefix="/api")

    @app.route("/")
    def home():
        return jsonify({
            "message": "AI Code Review Assistant Backend Running!"
        })

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)