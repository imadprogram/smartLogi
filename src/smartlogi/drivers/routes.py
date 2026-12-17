from fastapi import APIRouter, Depends, HTTPException
from ..auth.dependencies import require_roles, get_current_user
from sqlalchemy.orm import Session

from ..database.session import get_db
from .models import Driver
from .schemas import DriverCreate, DriverUpdate, DriverResponse
from .repository import DriverRepository
from .service import DriverService

router = APIRouter()
admin_router = APIRouter(dependencies=[Depends(require_roles("admin"))])


@admin_router.post("/", response_model=DriverResponse, status_code=201)
def create_driver(
    driver: DriverCreate,
    db: Session = Depends(get_db)
):
    repository = DriverRepository(db)
    service = DriverService(repository)
    return service.create(driver)



@router.get("/me", response_model=DriverResponse)
def get_my_profile(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    if user.role != "driver":
        raise HTTPException(status_code=403, detail="Access denied")

    profile_id = user.driver_id

    if not profile_id:
        raise HTTPException(status_code=404, detail="Profile not linked")

    profile = db.get(Driver, profile_id)

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile

@admin_router.get("/", response_model=list[DriverResponse])
def get_all_drivers(db: Session = Depends(get_db)):
    repository = DriverRepository(db)
    service = DriverService(repository)
    return service.get_all()


@admin_router.get("/{driver_id}", response_model=DriverResponse)
def get_driver(
    driver_id: int,
    db: Session = Depends(get_db)
):
    repository = DriverRepository(db)
    service = DriverService(repository)

    driver = service.get_by_id(driver_id)

    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    return driver


@admin_router.patch("/{driver_id}", response_model=DriverResponse)
def update_driver(
    driver_id: int,
    data: DriverUpdate,
    db: Session = Depends(get_db)
):
    repository = DriverRepository(db)
    service = DriverService(repository)

    driver = service.update(driver_id, data)

    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    return driver


@admin_router.delete("/{driver_id}")
def delete_driver(
    driver_id: int,
    db: Session = Depends(get_db)
):
    repository = DriverRepository(db)
    service = DriverService(repository)

    deleted = service.delete(driver_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Driver not found")

    return {"message": "Driver deleted successfully"}

router.include_router(admin_router)
