from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import User


def get_user_by_email(db: Session, email: str):
    statement = select(User).where(User.email == email.lower())
    return db.scalar(statement)


def get_user_by_id(db: Session, user_id: int):
    return db.get(User, user_id)


def create_user(db: Session, data: dict):
    user = User(**data)
    db.add(user)
    db.flush()
    return user
