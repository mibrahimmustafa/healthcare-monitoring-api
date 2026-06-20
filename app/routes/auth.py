"""Authentication routes — simplified for demo."""
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestBearer
from pydantic import BaseModel
from jose import jwt
from app.core.config import get_settings

router = APIRouter()
oauth2_scheme = OAuth2PasswordRequestBearer(tokenUrl="api/v1/auth/login")

settings = get_settings()


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserLogin(BaseModel):
    username: str
    password: str


# Demo user — in production, use a real user database
DEMO_USERS = {
    "admin": "admin123",
    "doctor": "doctor123",
}


@router.post("/login", response_model=Token)
async def login(user: UserLogin):
    if user.username not in DEMO_USERS or DEMO_USERS[user.username] != user.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    token = jwt.encode(
        {"sub": user.username, "exp": expire},
        settings.secret_key,
        algorithm=settings.algorithm,
    )
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me")
async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )
        return {"username": payload.get("sub")}
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )