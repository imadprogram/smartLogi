from fastapi import HTTPException
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from ..senders.models import Sender
from ..drivers.models import Driver
from . import repository, security


def register_user(db: Session, data):
    email = str(data.email).lower()

    try:
        if repository.get_user_by_email(db, email):
            raise HTTPException(
                status_code=409,
                detail="An account with this email already exists",
            )

        sender_id = None
        driver_id = None

        if data.role == "sender":
            statement = select(Sender).where(
                func.lower(Sender.email) == email
            )
            profile = db.scalar(statement)

            if not profile:
                raise HTTPException(
                    status_code=404,
                    detail="No sender profile exists with this email",
                )

            sender_id = profile.id

        elif data.role == "driver":
            statement = select(Driver).where(
                func.lower(Driver.email) == email
            )
            profile = db.scalar(statement)

            if not profile:
                raise HTTPException(
                    status_code=404,
                    detail="No driver profile exists with this email",
                )

            driver_id = profile.id

        user = repository.create_user(
            db,
            {
                "email": email,
                "hashed_password": security.hash_password(data.password),
                "role": data.role,
                "sender_id": sender_id,
                "driver_id": driver_id,
            },
        )

        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise


def login_user(db: Session, data):
    email = str(data.email).lower()
    user = repository.get_user_by_email(db, email)

    if not user or not security.verify_password(
        data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    token = security.create_access_token(user.id, user.role)

    return {
        "access_token": token,
        "token_type": "bearer",
    }
