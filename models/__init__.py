from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db(app):
    # Remove db.init_app(app) since it's already initialized in app.py
    with app.app_context():
        # Import models here to avoid circular imports
        from .user import User
        from .quiz import Quiz, Question
        from .subject import Subject, Chapter
        
        db.create_all()
        
        # Create admin user if it doesn't exist
        admin = User.query.filter_by(email='admin@gmail.com').first()
        if not admin:
            admin = User(
                name='Administrator',
                email='admin@gmail.com',
                password='admin@12345',
                classes='admin'
            )
            db.session.add(admin)
            db.session.commit()
