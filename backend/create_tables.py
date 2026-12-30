from app import create_app
from extensions import db

from models.user import User
from models.project import Project
from models.review import Review
from models.review_finding import ReviewFinding

app = create_app()

with app.app_context():
    db.create_all()
    print("All database tables created successfully!")