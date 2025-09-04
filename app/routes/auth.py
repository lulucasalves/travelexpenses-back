from flask import Blueprint, request, g, abort
from services.auth import (
    auth_service,
    recuperate_password_service,
    change_password_service,
)
from schemas.auth import (
    AuthRequestSchema,
    RecuperatePasswordRequestSchema,
    ChangePasswordRequestSchema,
)
from pydantic import ValidationError

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/auth", methods=["POST"])
def auth():
    try:
        data = AuthRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return auth_service(data, g)


@auth_bp.route("/recuperate-password", methods=["POST"])
def recuperate_password():
    try:
        data = RecuperatePasswordRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return recuperate_password_service(data, g)


@auth_bp.route("/change-password", methods=["POST"])
def change_password():
    try:
        data = ChangePasswordRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return change_password_service(data)
