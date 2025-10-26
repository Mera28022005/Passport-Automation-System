from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()  # Initialize SQLAlchemy

class User(db.Model):
    __tablename__ = 'tech'  # Table name in MySQL

    # Define the columns (fields) for the tech table
    id = db.Column(db.Integer, primary_key=True)  # ID column (Primary Key)
    name = db.Column(db.String(100), nullable=False)  # User's name
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)  # Email (must be unique)
    password = db.Column(db.String(200), nullable=False)  # Encrypted password
    status = db.Column(db.String(20), default="Pending")  # Application status
    is_verified = db.Column(db.Boolean, default=False)  # Email verification status
    otp = db.Column(db.String(6), nullable=True)  # OTP for email verification
    mobile = db.Column(db.String(15), nullable=True)  # Optional mobile number
    created_at = db.Column(db.DateTime, default=db.func.now())  # Record creation timestamp

    def __repr__(self):
        return f'<User {self.name}>'
