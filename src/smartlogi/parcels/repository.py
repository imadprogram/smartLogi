from sqlalchemy import select, asc, desc
from sqlalchemy.orm import Session

from .models import Parcel


def create_parcel(db: Session, data: dict):
    parcel = Parcel(**data)
    db.add(parcel)
    db.flush()
    return parcel


def get_parcel_by_id(db: Session, parcel_id: int):
    return db.get(Parcel, parcel_id)


def get_all_parcels(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    status: str | None = None,
    sender_id: int | None = None,
    recipient_id: int | None = None,
    driver_id: int | None = None,
    zone_id: int | None = None,
    sort_by: str = "id",
    order: str = "asc",
):
    statement = select(Parcel)

    if status:
        statement = statement.where(Parcel.status == status)

    if sender_id is not None:
        statement = statement.where(Parcel.sender_id == sender_id)

    if recipient_id is not None:
        statement = statement.where(Parcel.recipient_id == recipient_id)

    if driver_id is not None:
        statement = statement.where(Parcel.driver_id == driver_id)

    if zone_id is not None:
        statement = statement.where(Parcel.zone_id == zone_id)

    sort_columns = {
        "id": Parcel.id,
        "weight": Parcel.weight,
        "status": Parcel.status,
    }

    column = sort_columns[sort_by]

    if order == "desc":
        statement = statement.order_by(desc(column))
    else:
        statement = statement.order_by(asc(column))

    statement = statement.offset(skip).limit(limit)

    return db.scalars(statement).all()


def update_parcel(db: Session, parcel, data: dict):
    for key, value in data.items():
        setattr(parcel, key, value)

    db.flush()
    return parcel


def delete_parcel(db: Session, parcel):
    db.delete(parcel)
    db.flush()