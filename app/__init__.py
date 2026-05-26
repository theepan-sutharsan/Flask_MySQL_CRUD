from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    # Import models to register them with SQLAlchemy
    from app.Models.student_model import Student
    from app.Models.course_model import Course

    # Register blueprints
    from app.routes.student_route import student_bp
    from app.routes.course_route import course_bp

    app.register_blueprint(student_bp)
    app.register_blueprint(course_bp)

    @app.route('/')
    def home():
        return 'Hello World!'

    return app
