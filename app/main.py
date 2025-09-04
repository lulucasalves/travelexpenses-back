from flask import Flask, request, g as global_variables

from routes.auth import auth_bp
from routes.user import user_bp
from routes.currency import currency_bp
from routes.travels import travels_bp
from routes.expense_type import expense_type_bp
from routes.expenses import expenses_bp
from flask_mail import Mail
import os
from dotenv import load_dotenv
from configurations.request_items import request_items
from db import db


load_dotenv()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("MYSQL_URI")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = os.getenv("MAIL_USERNAME")
app.config['MAIL_PASSWORD'] = os.getenv("MAIL_PASSWORD")
app.config['MAIL_DEFAULT_SENDER'] = (
    'travel-expense', os.getenv("MAIL_USERNAME"))

mail = Mail(app)


@app.before_request
def get_request_items():
    request_items(request, global_variables, mail)


app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(currency_bp)
app.register_blueprint(travels_bp)
app.register_blueprint(expense_type_bp)
app.register_blueprint(expenses_bp)

if __name__ == "__main__":
    app.run(debug=True)
