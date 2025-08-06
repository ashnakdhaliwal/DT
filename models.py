from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
class UserEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    timestamp = db.Column(db.String(100), nullable=False)