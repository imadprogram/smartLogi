from fastapi import APIRouter, Depends, HTTPException
from ..auth.dependencies import require_roles
from sqlalchemy.orm import Session

from ..database.session import get_db
from .schemas import ZoneCreate, ZoneUpdate, ZoneResponse
from .repository import ZoneRepository
from .service import ZoneService

router = APIRouter(dependencies=[Depends(require_roles("admin"))])


@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(
    zone: ZoneCreate,
    db: Session = Depends(get_db)
):
    repository = ZoneRepository(db)
    service = ZoneService(repository)
    return service.create(zone)


@router.get("/", response_model=list[ZoneResponse])
def get_all_zones(db: Session = Depends(get_db)):
    repository = ZoneRepository(db)
    service = ZoneService(repository)
    return service.get_all()


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(
    zone_id: int,
    db: Session = Depends(get_db)
):
    repository = ZoneRepository(db)
    service = ZoneService(repository)

    zone = service.get_by_id(zone_id)

    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")

    return zone


@router.patch("/{zone_id}", response_model=ZoneResponse)
def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    db: Session = Depends(get_db)
):
    repository = ZoneRepository(db)
    service = ZoneService(repository)

    zone = service.update(zone_id, data)

    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")

    return zone


@router.delete("/{zone_id}")
def delete_zone(
    zone_id: int,
    db: Session = Depends(get_db)
):
    repository = ZoneRepository(db)
    service = ZoneService(repository)

    deleted = service.delete(zone_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Zone not found")

    return {"message": "Zone deleted successfully"}
