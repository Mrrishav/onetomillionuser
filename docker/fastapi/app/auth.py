from fastapi import APIRouter, HTTPException, Request, Depends
from pydantic import BaseModel
import jwt
from datetime import datetime, timedelta
from redis_session import store_token, get_token, delete_token
from db import get_user
import os

SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/login")
async def login(request: LoginRequest):
    username = request.username
    password = request.password

    user = await get_user(username)
    if not user or user['password'] != password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    expiration = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token_data = {
        "sub": username,
        "exp": expiration
    }
    token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)

    await store_token(username, token, ACCESS_TOKEN_EXPIRE_MINUTES)
    return {"access_token": token, "token_type": "bearer"}

@router.get("/verify")
async def verify_token(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authorization header missing")

    token = auth_header.split(" ")[1]
    payload = decode_token(token)
    stored_token = await get_token(payload["sub"])
    
    if stored_token != token:
        raise HTTPException(status_code=401, detail="Token mismatch or expired")
    
    return {"status": "valid", "user": payload["sub"]}

@router.post("/logout")
async def logout(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authorization header missing")

    token = auth_header.split(" ")[1]
    payload = decode_token(token)
    await delete_token(payload["sub"])
    return {"status": "logged out"}
