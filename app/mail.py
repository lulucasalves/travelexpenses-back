from flask_mail import Message


def send_mail(mail, email, subject, body):
    msg = Message(subject,
                  recipients=[email])
    msg.body = body
    mail.send(msg)
    return "Email sent!"
