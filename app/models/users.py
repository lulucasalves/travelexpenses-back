from db import db
from datetime import datetime
from .currencies import Currency


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    main_currency = db.Column(
        db.Integer, db.ForeignKey(Currency.id), nullable=True, default=1
    )
    recuperate_password_expires_at = db.Column(db.DateTime, nullable=True)
    recuperate_password_token = db.Column(db.String(32), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )
