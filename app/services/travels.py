from models.travels import Travels
from models.users import User
from models.currencies import Currency
from models.expenses import Expenses
from sqlalchemy.exc import SQLAlchemyError
from db import db
from datetime import datetime
from flask import abort


def create_travel_service(req, g):
    user = User.query.filter_by(id=g.user["id"]).first()

    if not user:
        abort(404, "User not found")

    currency = Currency.query.filter_by(id=req.currency).first()

    if not currency:
        abort(404, "Currency not found")

    travel_exists = Travels.query.filter_by(
        name=req.name, user_id=user.id).first()

    if travel_exists:
        abort(400, "Travel with this name already exists")

    travel = Travels(
        name=req.name,
        start_date=datetime.strptime(req.start_date, "%Y-%m-%d"),
        end_date=datetime.strptime(req.end_date, "%Y-%m-%d"),
        budget=req.budget,
        currency=req.currency,
        user_id=user.id,
    )
    db.session.add(travel)
    db.session.commit()

    return {"message": "Travel created successfully"}


def change_travel_service(id, data, g):
    user_id = g.user["id"]

    travel = Travels.query.filter_by(id=id).first()

    if not travel:
        abort(404, "Travel not found")

    if travel.user_id != user_id:
        abort(403, "You are not authorized to update this travel")

    if data.name:
        travel.name = data.name
    if data.start_date:
        travel.start_date = datetime.strptime(data.start_date, "%Y-%m-%d")
    if data.end_date:
        travel.end_date = datetime.strptime(data.end_date, "%Y-%m-%d")
    if data.budget:
        travel.budget = data.budget
    if data.currency:
        travel.currency = data.currency

    db.session.commit()

    return {"message": "Travel updated successfully"}


def get_travels_service(req, g):
    page = req.args.get("page", 1, type=int)
    items = req.args.get("items", 10, type=int)

    user_id = g.user["id"]

    travels = (
        Travels.query.filter_by(user_id=user_id)
        .order_by(Travels.created_at.desc())
        .paginate(page=page, per_page=items)
    )

    if not travels:
        abort(404, "Travels not found")

    return [travel.as_dict() for travel in travels]


def get_travel_service(id, g):
    user_id = g.user["id"]

    travel = Travels.query.filter_by(id=id, user_id=user_id).first()

    if not travel:
        abort(404, "Travel not found")

    return travel.as_dict()


def delete_travel_service(id, g):
    user_id = g.user["id"]

    try:
        with db.session.begin():
            travel = Travels.query.filter_by(id=id).first()

            if not travel:
                abort(404, "Travel not found")

            if travel.user_id != user_id:
                abort(403, "You are not authorized to update this travel")

            expenses = Expenses.query.filter_by(travel_id=travel.id).all()

            for expense in expenses:
                db.session.delete(expense)

            db.session.delete(travel)

        return {"message": "Travel deleted successfully"}

    except SQLAlchemyError:
        db.session.rollback()
        abort(500, "An error occurred while deleting travel")
