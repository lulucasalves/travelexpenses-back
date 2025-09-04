import requests
from datetime import datetime, timedelta
from db import db
from models.currencies_compare import CurrenciesCompare
from models.currencies import Currency


def get_currencies_service():
    currencies = Currency.query.all()
    return [currency.as_dict() for currency in currencies]


def compare_currencies_service(currency1: str, currency2: str):
    currencies_compare = (
        CurrenciesCompare.query.filter_by(currency1=currency1, currency2=currency2)
        .order_by(CurrenciesCompare.updated_at.desc())
        .first()
    )

    if (
        currencies_compare
        and currencies_compare.updated_at > datetime.utcnow() - timedelta(hours=6)
    ):
        return currencies_compare.as_dict()

    try:
        url = f"https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{currency2.lower()}.json"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        rate = float(data[currency2.lower()][currency1.lower()])

    except Exception as e:
        return {"error": str(e)}

    if currencies_compare:
        currencies_compare.rate = rate
        currencies_compare.updated_at = datetime.utcnow()
    else:
        currencies_compare = CurrenciesCompare(
            currency1=currency1,
            currency2=currency2,
            rate=rate,
        )
        db.session.add(currencies_compare)

    db.session.commit()

    return currencies_compare.as_dict()
