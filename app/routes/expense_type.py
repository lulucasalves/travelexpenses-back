from flask import Blueprint
from services.expense_type import get_expense_types_service


expense_type_bp = Blueprint("expense_type", __name__)


@expense_type_bp.route("/expense_type", methods=["GET"])
def get_expense_types():
    return get_expense_types_service()
