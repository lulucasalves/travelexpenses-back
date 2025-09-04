from models.users import User
import bcrypt
from db import db
import jwt
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import secrets
from flask import abort
from mail import send_mail

load_dotenv()


def auth_service(req, g):
    email = req.email
    password = req.password

    user = User.query.filter_by(email=email).first()

    if not user:
        user = register_user(req)
        return encode_token({"id": user.id, "email": user.email, "main_currency": user.main_currency})
    else:
        if verify_password(password, user.password):
            return encode_token({"id": user.id, "email": user.email, "main_currency": user.main_currency})
        else:
            abort(400, "Invalid password")


def recuperate_password_service(req, g):
    email = req.email
    user = User.query.filter_by(email=email).first()
    user.recuperate_password_expires_at = datetime.now() + timedelta(minutes=10)
    user.recuperate_password_token = secrets.token_hex(3)
    send_mail(g.mail, email, "Recuperate Password",
              "Your password is: " + user.recuperate_password_token)
    db.session.commit()
    if not user:
        abort(404, "User not found")
    return {"message": "The Email was send for recuperate the password"}


def change_password_service(req):
    token = req.token
    password = req.password
    user = User.query.filter_by(recuperate_password_token=token).first()

    if not user:
        abort(404, "User not found")

    if user.recuperate_password_expires_at < datetime.now():
        abort(403, "The token has expired")

    user.password = hash_password(password)
    user.recuperate_password_expires_at = datetime.now()
    db.session.commit()
    return {"message": "Password changed successfully"}


def register_user(req):
    email = req.email
    password = hash_password(req.password)

    user = User(email=email, password=password)

    db.session.add(user)
    db.session.commit()
    db.session.refresh(user)

    return user


def hash_password(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())


def verify_password(password, hashed_password):
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))


def decode_token(token):
    return jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])


def encode_token(user):
    return {
        "token": jwt.encode(user, os.getenv("JWT_SECRET"), algorithm="HS256"),
    }
