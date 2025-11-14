from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
import os
from datetime import datetime, timedelta

USERS_DB = {
    "admin":{"username":"admin","password":"adminpass","role":"admin"},
    "user":{"username":"user","password":"userpass","role":"user"}
}

SECRET_KEY = os.getenv("JWT_SECRET", "secret")
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

def create_access_token(data: dict):
    to_encode = data.copy()
    to_encode.update({"exp": datetime.utcnow()+timedelta(hours=1)})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
