from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
from ..db.db import db
from ..core.auth import get_password_hash, verify_password, create_access_token, create_refresh_token
from ..models.schemas import ProjectOut
from pydantic import BaseModel, EmailStr

router = APIRouter()

class SignupRequest(BaseModel):
    email: EmailStr
    password: str

class LoginRequest(SignupRequest): pass

@router.post("/signup")
async def signup(payload: SignupRequest):
    existing = await db.users.find_one({"email": payload.email})
    if existing:
        raise HTTPException(400, "Email already exists")
    hashed = get_password_hash(payload.password)
    doc = {"email": payload.email, "hashed_password": hashed, "created_at": datetime.utcnow()}
    res = await db.users.insert_one(doc)
    access = create_access_token({"sub": payload.email})
    refresh = create_refresh_token({"sub": payload.email})
    await db.refresh_tokens.insert_one({"email": payload.email, "token": refresh, "created_at": datetime.utcnow()})
    return {"access_token": access, "refresh_token": refresh}

@router.post("/login")
async def login(payload: LoginRequest):
    user = await db.users.find_one({"email": payload.email})
    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise HTTPException(400, "Invalid credentials")
    access = create_access_token({"sub": payload.email})
    refresh = create_refresh_token({"sub": payload.email})
    await db.refresh_tokens.insert_one({"email": payload.email, "token": refresh, "created_at": datetime.utcnow()})
    return {"access_token": access, "refresh_token": refresh}
