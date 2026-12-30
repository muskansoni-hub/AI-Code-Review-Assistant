from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

db = SQLAlchemy()

# JWTManager instance used for handling JWT authentication
jwt = JWTManager()