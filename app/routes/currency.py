from flask import Blueprint
from services.currency import get_currencies_service, compare_currencies_service


currency_bp = Blueprint("currency", __name__)


@currency_bp.route("/currency", methods=["GET"])
def get_currencies():
    return get_currencies_service()


@currency_bp.route(
    "/currency/compare/<string:currency1>/<string:currency2>", methods=["GET"]
)
def compare_currencies(currency1, currency2):
    return compare_currencies_service(currency1, currency2)
