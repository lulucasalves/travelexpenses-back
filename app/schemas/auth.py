from pydantic import BaseModel, validator

class AuthRequestSchema(BaseModel):
    email: str
    
    @validator("email")
    def email_length(cls, v):
        if len(v) < 6:
            raise ValueError("Email must be at least 6 characters long")
        if len(v) > 100:
            raise ValueError("Email must be less than 100 characters long")
        if "@" and "." not in v:
            raise ValueError("Email is not valid")
        return v
    
    password: str

    @validator("password")
    def password_length(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters long")
        if len(v) > 30:
            raise ValueError("Password must be less than 30 characters long")
        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain at least one number")
        if not any(char.isupper() for char in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(char.islower() for char in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(char.isascii() for char in v):
            raise ValueError("Password must contain at least one special character")
        return v

class RecuperatePasswordRequestSchema(BaseModel):
    email: str
    
class ChangePasswordRequestSchema(BaseModel):
    password: str
    token: str
    
    @validator("password")
    def password_length(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters long")
        if len(v) > 30:
            raise ValueError("Password must be less than 30 characters long")
        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain at least one number")
        if not any(char.isupper() for char in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(char.islower() for char in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(char.isascii() for char in v):
            raise ValueError("Password must contain at least one special character")
        return v