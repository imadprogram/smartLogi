from fastapi import APIRouter, Depends, HTTPException
from ..auth.dependencies import require_roles, get_current_user
from sqlalchemy.orm import Session

from ..database.session import get_db
from .models import Sender
from .schemas import SenderCreate, SenderUpdate, SenderResponse
from .repository import SenderRepository
from .service import SenderService

router = APIRouter()
admin_router = APIRouter(dependencies=[Depends(require_roles("admin"))])


@admin_router.post("/", response_model=SenderResponse, status_code=201)
def create_sender(
    sender: SenderCreate,
    db: Session = Depends(get_db)
):
    repository = SenderRepository(db)
    service = SenderService(repository)
    return service.create(sender)



@router.get("/me", response_model=SenderResponse)
def get_my_profile(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    if user.role != "sender":
        raise HTTPException(status_code=403, detail="Access denied")

    profile_id = user.sender_id

    if not profile_id:
        raise HTTPException(status_code=404, detail="Profile not linked")

    profile = db.get(Sender, profile_id)

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile

@admin_router.get("/", response_model=list[SenderResponse])
def get_all_senders(db: Session = Depends(get_db)):
    repository = SenderRepository(db)
    service = SenderService(repository)
    return service.get_all()


@admin_router.get("/{sender_id}", response_model=SenderResponse)
def get_sender(
    sender_id: int,
    db: Session = Depends(get_db)
):
    repository = SenderRepository(db)
    service = SenderService(repository)

    sender = service.get_by_id(sender_id)

    if not sender:
        raise HTTPException(status_code=404, detail="Sender not found")

    return sender


@admin_router.patch("/{sender_id}", response_model=SenderResponse)
def update_sender(
    sender_id: int,
    data: SenderUpdate,
    db: Session = Depends(get_db)
):
    repository = SenderRepository(db)
    service = SenderService(repository)

    sender = service.update(sender_id, data)

    if not sender:
        raise HTTPException(status_code=404, detail="Sender not found")

    return sender


@admin_router.delete("/{sender_id}")
def delete_sender(
    sender_id: int,
    db: Session = Depends(get_db)
):
    repository = SenderRepository(db)
    service = SenderService(repository)

    deleted = service.delete(sender_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Sender not found")

    return {"message": "Sender deleted successfully"}

router.include_router(admin_router)
