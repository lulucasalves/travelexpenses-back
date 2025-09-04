from services.auth import decode_token

def request_items(request, global_variables, mail):
    accept_language = request.headers.get("Accept-Language")
    global_variables.accept_language = accept_language.split(",")[0] if accept_language else None
    global_variables.mail = mail
    
    if "Authorization" in request.headers:
        authorization = request.headers.get("Authorization")
        global_variables.user = decode_token(authorization.split(" ")[1]) if authorization.split(" ")[1] else None

