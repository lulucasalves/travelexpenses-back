from flask import Blueprint, request, g, abort
from services.user import change_user_service, get_user_service
from middleware.auth import login_required
from schemas.user import ChangeUserRequestSchema
from pydantic import ValidationError

user_bp = Blueprint("user", __name__)


@user_bp.route("/user", methods=["PUT"])
@login_required
def update_user():
    try:
        data = ChangeUserRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return change_user_service(data, g)


@user_bp.route("/user", methods=["GET"])
@login_required
def get_user():
    return get_user_service(g)
