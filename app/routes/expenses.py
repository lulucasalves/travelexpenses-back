from flask import Blueprint, request, g, abort
from services.expenses import (
    change_expense_service,
    get_expense_service,
    get_expenses_service,
    create_expense_service,
    delete_expense_service,
)
from middleware.auth import login_required
from schemas.expenses import ChangeExpenseRequestSchema, CreateExpenseRequestSchema
from pydantic import ValidationError

expenses_bp = Blueprint("expenses", __name__)


@expenses_bp.route("/expenses", methods=["POST"])
@login_required
def create_expense():
    try:
        data = CreateExpenseRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return create_expense_service(data, g)


@expenses_bp.route("/expenses/<int:id>", methods=["PUT"])
@login_required
def update_expense(id):
    try:
        data = ChangeExpenseRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return change_expense_service(id, data, g)


@expenses_bp.route("/travel-expenses/<int:id>", methods=["GET"])
@login_required
def get_expenses(id):
    return get_expenses_service(id, request, g)


@expenses_bp.route("/expenses/<int:id>", methods=["GET"])
@login_required
def get_expense(id):
    return get_expense_service(id, g)


@expenses_bp.route("/expenses/<int:id>", methods=["DELETE"])
@login_required
def delete_expense(id):
    return delete_expense_service(id, g)
