from flask_sqlalchemy import SQLAlchemy

# db will be imported from app
from app import db

class Compliance(db.Model):
    __tablename__ = 'compliances'
    id = db.Column(db.Integer, primary_key=True)
    act_name = db.Column(db.String(200), nullable=False)
    return_type = db.Column(db.String(100))
    form_name = db.Column(db.String(50))
    due_date = db.Column(db.Date)  # store as Date type
    department = db.Column(db.String(100))
    reminder_days = db.Column(db.Integer, default=1)
    email_recipients = db.Column(db.String(500))
