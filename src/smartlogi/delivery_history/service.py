from sqlalchemy.orm import Session

from . import repository


def get_parcel_history(db: Session, parcel_id: int):
    return repository.get_parcel_history(db, parcel_id)
