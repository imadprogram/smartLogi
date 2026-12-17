from fastapi import HTTPException
from sqlalchemy.orm import Session

from . import repository
from ..drivers.models import Driver
from ..delivery_history import repository as history_repository


def validate_driver(db: Session, driver_id: int | None, zone_id: int):
    if driver_id is None:
        return

    driver = db.get(Driver, driver_id)

    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    if driver.zone_id != zone_id:
        raise HTTPException(
            status_code=400,
            detail="Driver does not belong to this parcel's zone",
        )


def create_parcel(db: Session, data):
    try:
        validate_driver(db, data.driver_id, data.zone_id)

        parcel = repository.create_parcel(
            db,
            data.model_dump()
        )

        history_repository.create_history(
            db,
            parcel.id,
            "pending",
            "Parcel created",
        )

        db.commit()
        db.refresh(parcel)

        return parcel

    except Exception:
        db.rollback()
        raise


def get_parcel_by_id(db: Session, parcel_id: int):
    parcel = repository.get_parcel_by_id(db, parcel_id)

    if not parcel:
        raise HTTPException(status_code=404, detail="Parcel not found")

    return parcel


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
    return repository.get_all_parcels(
        db=db,
        skip=skip,
        limit=limit,
        status=status,
        sender_id=sender_id,
        recipient_id=recipient_id,
        driver_id=driver_id,
        zone_id=zone_id,
        sort_by=sort_by,
        order=order,
    )


def update_parcel(db: Session, parcel_id: int, data):
    parcel = get_parcel_by_id(db, parcel_id)

    try:
        update_data = data.model_dump(exclude_unset=True)

        history_note = update_data.pop("history_note", None)

        old_status = parcel.status

        new_zone_id = update_data.get("zone_id", parcel.zone_id)
        new_driver_id = update_data.get("driver_id", parcel.driver_id)

        validate_driver(db, new_driver_id, new_zone_id)

        new_status = update_data.get("status", old_status)
        delivery_proof = update_data.get(
            "delivery_proof",
            parcel.delivery_proof,
        )

        if new_status == "delivered" and not delivery_proof:
            raise HTTPException(
                status_code=400,
                detail="Delivery proof is required before marking a parcel as delivered",
            )

        updated_parcel = repository.update_parcel(
            db,
            parcel,
            update_data,
        )

        if new_status != old_status:
            history_repository.create_history(
                db,
                parcel.id,
                new_status,
                history_note,
            )

        db.commit()
        db.refresh(updated_parcel)

        return updated_parcel

    except Exception:
        db.rollback()
        raise


def delete_parcel(db: Session, parcel_id: int):
    parcel = get_parcel_by_id(db, parcel_id)

    try:
        repository.delete_parcel(db, parcel)
        db.commit()

    except Exception:
        db.rollback()
        raise