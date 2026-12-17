from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from ..database.session import get_db
from ..auth.dependencies import (
    get_current_user,
    require_roles,
    check_parcel_access,
)
from . import service
from .schemas import ParcelCreate, ParcelUpdate, ParcelResponse
from ..delivery_history import service as history_service
from ..delivery_history.schemas import DeliveryHistoryResponse

router = APIRouter()


@router.post("/", response_model=ParcelResponse)
def create_parcel(
    parcel: ParcelCreate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "sender")),
):
    if user.role == "sender":
        if not user.sender_id:
            raise HTTPException(403, detail="Sender profile not linked")

        parcel_data = parcel.model_copy(
            update={"sender_id": user.sender_id}
        )
    else:
        parcel_data = parcel

    return service.create_parcel(db, parcel_data)


@router.get("/", response_model=list[ParcelResponse])
def get_all_parcels(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status: str | None = None,
    sender_id: int | None = Query(None, gt=0),
    recipient_id: int | None = Query(None, gt=0),
    driver_id: int | None = Query(None, gt=0),
    zone_id: int | None = Query(None, gt=0),
    sort_by: str = Query("id", pattern="^(id|weight|status)$"),
    order: str = Query("asc", pattern="^(asc|desc)$"),
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    if user.role == "sender":
        if not user.sender_id:
            raise HTTPException(403, detail="Sender profile not linked")
        sender_id = user.sender_id

    elif user.role == "driver":
        if not user.driver_id:
            raise HTTPException(403, detail="Driver profile not linked")
        driver_id = user.driver_id

    return service.get_all_parcels(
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


@router.get("/{parcel_id}", response_model=ParcelResponse)
def get_parcel(
    parcel_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    parcel = service.get_parcel_by_id(db, parcel_id)
    check_parcel_access(parcel, user)
    return parcel


@router.patch("/{parcel_id}", response_model=ParcelResponse)
def update_parcel(
    parcel_id: int,
    data: ParcelUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin", "driver")),
):
    parcel = service.get_parcel_by_id(db, parcel_id)
    check_parcel_access(parcel, user)

    if user.role == "driver":
        update_data = data.model_dump(exclude_unset=True)
        allowed_fields = {"status", "delivery_proof", "history_note"}

        if not update_data:
            raise HTTPException(400, detail="No update data provided")

        if not set(update_data).issubset(allowed_fields):
            raise HTTPException(
                403,
                detail="Drivers can only update delivery status and proof",
            )

    return service.update_parcel(db, parcel_id, data)


@router.delete("/{parcel_id}")
def delete_parcel(
    parcel_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_roles("admin")),
):
    service.delete_parcel(db, parcel_id)
    return {"message": "Parcel deleted successfully"}


@router.get(
    "/{parcel_id}/history",
    response_model=list[DeliveryHistoryResponse],
)
def get_parcel_history(
    parcel_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    parcel = service.get_parcel_by_id(db, parcel_id)
    check_parcel_access(parcel, user)

    return history_service.get_parcel_history(db, parcel_id)
