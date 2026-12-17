from fastapi import APIRouter, Depends, HTTPException
from ..auth.dependencies import require_roles
from sqlalchemy.orm import Session

from ..database.session import get_db
from .schemas import RecipientCreate, RecipientUpdate, RecipientResponse
from .repository import RecipientRepository
from .service import RecipientService

router = APIRouter(dependencies=[Depends(require_roles("admin"))])


@router.post("/", response_model=RecipientResponse, status_code=201)
def create_recipient(
    recipient: RecipientCreate,
    db: Session = Depends(get_db)
):
    repository = RecipientRepository(db)
    service = RecipientService(repository)
    return service.create(recipient)


@router.get("/", response_model=list[RecipientResponse])
def get_all_recipients(db: Session = Depends(get_db)):
    repository = RecipientRepository(db)
    service = RecipientService(repository)
    return service.get_all()


@router.get("/{recipient_id}", response_model=RecipientResponse)
def get_recipient(
    recipient_id: int,
    db: Session = Depends(get_db)
):
    repository = RecipientRepository(db)
    service = RecipientService(repository)

    recipient = service.get_by_id(recipient_id)

    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")

    return recipient


@router.patch("/{recipient_id}", response_model=RecipientResponse)
def update_recipient(
    recipient_id: int,
    data: RecipientUpdate,
    db: Session = Depends(get_db)
):
    repository = RecipientRepository(db)
    service = RecipientService(repository)

    recipient = service.update(recipient_id, data)

    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")

    return recipient


@router.delete("/{recipient_id}")
def delete_recipient(
    recipient_id: int,
    db: Session = Depends(get_db)
):
    repository = RecipientRepository(db)
    service = RecipientService(repository)

    deleted = service.delete(recipient_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Recipient not found")

    return {"message": "Recipient deleted successfully"}