from models.expense_type import ExpenseType


def get_expense_types_service():
    expense_types = ExpenseType.query.all()
    return [expense_type.as_dict() for expense_type in expense_types]
