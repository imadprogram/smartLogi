from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import DeliveryHistory


def create_history(
    db: Session,
    parcel_id: int,
    status: str,
    note: str | None = None,
) -> DeliveryHistory:
    history = DeliveryHistory(
        parcel_id=parcel_id,
        status=status,
        note=note,
    )

    db.add(history)
    db.flush()

    return history


def get_parcel_history(db: Session, parcel_id: int):
    statement = (
        select(DeliveryHistory)
        .where(DeliveryHistory.parcel_id == parcel_id)
        .order_by(DeliveryHistory.created_at, DeliveryHistory.id)
    )

    return db.scalars(statement).all()
