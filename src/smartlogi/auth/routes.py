from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.session import get_db
from . import service
from .schemas import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse,
)
from .dependencies import get_current_user

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=201)
def register(
    data: UserRegister,
    db: Session = Depends(get_db),
):
    return service.register_user(db, data)


@router.post("/login", response_model=TokenResponse)
def login(
    data: UserLogin,
    db: Session = Depends(get_db),
):
    return service.login_user(db, data)


@router.get("/me", response_model=UserResponse)
def get_me(user=Depends(get_current_user)):
    return user
