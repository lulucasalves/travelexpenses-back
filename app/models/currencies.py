from db import db


class Currency(db.Model):
    __tablename__ = "currencies"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    symbol = db.Column(db.String(120), nullable=False)

    def as_dict(self):
        return {"id": self.id, "name": self.name, "symbol": self.symbol}
