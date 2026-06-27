from fastapi import FastAPI
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
import uvicorn

app = FastAPI()

SECRET_KEY = "my_secret_key"

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

@app.post("/login")
def login(username: str, password: str):
    return {"token": "placeholder"}