from fastapi import FastAPI
import uvicorn
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends
from pydantic import BaseModel
from jose import jwt
from datetime import datetime, timedelta

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

@app.post("/login")
def login(username: str, password: str):
    return {"token": "placeholder"}