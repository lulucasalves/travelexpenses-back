from flask import Blueprint, request, g, abort
from services.travels import (
    change_travel_service,
    get_travel_service,
    get_travels_service,
    create_travel_service,
    delete_travel_service,
)
from middleware.auth import login_required
from schemas.travels import ChangeTravelRequestSchema, CreateTravelRequestSchema
from pydantic import ValidationError

travels_bp = Blueprint("travels", __name__)


@travels_bp.route("/travels", methods=["POST"])
@login_required
def create_travel():
    try:
        data = CreateTravelRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return create_travel_service(data, g)


@travels_bp.route("/travels/<int:id>", methods=["PUT"])
@login_required
def update_travel(id):
    try:
        data = ChangeTravelRequestSchema(**request.json)
    except ValidationError as e:
        abort(400, str(e))

    return change_travel_service(id, data, g)


@travels_bp.route("/travels", methods=["GET"])
@login_required
def get_travels():
    return get_travels_service(request, g)


@travels_bp.route("/travels/<int:id>", methods=["GET"])
@login_required
def get_travel(id):
    return get_travel_service(id, g)


@travels_bp.route("/travels/<int:id>", methods=["DELETE"])
@login_required
def delete_travel(id):
    return delete_travel_service(id, g)
