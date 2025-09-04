from models.expenses import Expenses
from models.travels import Travels
from db import db
from datetime import datetime
from flask import abort


def create_expense_service(req, g):
    travel = Travels.query.filter_by(
        user_id=g.user["id"], id=req.travel_id).first()

    if not travel:
        abort(404, "Travel not found")

    expense = Expenses(
        amount=req.amount,
        date=datetime.strptime(req.date, "%Y-%m-%d"),
        description=req.description,
        travel_id=travel.id,
    )

    db.session.add(expense)
    db.session.commit()

    return {"message": "Expense created successfully"}


def change_expense_service(id, data, g):
    expense = (
        Expenses.query
        .join(Travels, Expenses.travel_id == Travels.id)
        .filter(Expenses.id == id)
        .first()
    )

    if not expense:
        abort(404, "Expense not found")

    print(expense.travel)

    if expense.travel.user_id != g.user["id"]:
        abort(403, "You are not authorized to update this expense")

    if data.description:
        expense.description = data.description
    if data.date:
        expense.date = datetime.strptime(data.date, "%Y-%m-%d")
    if data.amount:
        expense.amount = data.amount

    db.session.commit()

    return {"message": "Expense updated successfully"}


def get_expenses_service(id, req, g):
    page = req.args.get("page", 1, type=int)
    items = req.args.get("items", 10, type=int)

    travel = Travels.query.filter_by(id=id, user_id=g.user["id"]).first()

    if not travel:
        abort(404, "Travel not found")

    expenses = (
        Expenses.query.filter_by(travel_id=travel.id)
        .order_by(Expenses.created_at.desc())
        .paginate(page=page, per_page=items)
    )

    if not expenses:
        abort(404, "Expenses not found")

    return [expense.as_dict() for expense in expenses]


def get_expense_service(id, g):
    expense = (
        Expenses.query
        .join(Travels, Expenses.travel_id == Travels.id)
        .filter(Expenses.id == id, Travels.user_id == g.user["id"])
        .first()
    )

    if not expense:
        abort(404, "Expense not found")

    return expense.as_dict()


def delete_expense_service(id, g):
    expense = (
        Expenses.query
        .join(Travels, Expenses.travel_id == Travels.id)
        .filter(Expenses.id == id)
        .first()
    )

    if not expense:
        abort(404, "Expense not found")

    if expense.travel.user_id != g.user["id"]:
        abort(403, "You are not authorized to update this expense")

    db.session.delete(expense)
    db.session.commit()

    return {"message": "Expense deleted successfully"}
