import jwt

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from ..database.session import get_db
from . import repository, security

bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
):
    try:
        payload = jwt.decode(
            credentials.credentials,
            security.settings.JWT_SECRET_KEY,
            algorithms=[security.settings.JWT_ALGORITHM],
        )
        user_id = int(payload["sub"])

    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = repository.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


def require_roles(*allowed_roles):
    def role_checker(user=Depends(get_current_user)):
        if user.role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this resource",
            )
        return user

    return role_checker


def check_parcel_access(parcel, user):
    if user.role == "admin":
        return

    if user.role == "sender" and parcel.sender_id == user.sender_id:
        return

    if user.role == "driver" and parcel.driver_id == user.driver_id:
        return

    raise HTTPException(
        status_code=403,
        detail="You do not have access to this parcel",
    )
