from models.users import User
from models.currencies import Currency
from db import db
from flask import abort


def get_user_service(g):
    user = User.query.filter_by(id=g.user["id"]).first()

    return {"id": user.id, "email": user.email, "main_currency": user.main_currency}


def change_user_service(req, g):
    user = get_user_service(g)

    if req.main_currency:
        currency = Currency.query.filter_by(id=req.main_currency).first()
        if not currency:
            abort(404, "Currency not found")
        user['main_currency'] = req.main_currency
        db.session.commit()

    return {"message": "User updated successfully"}
