from db import db
from datetime import datetime


class CurrenciesCompare(db.Model):
    __tablename__ = "currencies_compare"

    id = db.Column(db.Integer, primary_key=True)
    currency1 = db.Column(db.String(120), nullable=False)
    currency2 = db.Column(db.String(120), nullable=False)
    rate = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    def as_dict(self):
        return {
            "id": self.id,
            "currency1": self.currency1,
            "currency2": self.currency2,
            "rate": self.rate,
        }
