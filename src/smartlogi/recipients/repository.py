from sqlalchemy.orm import Session
from .models import Recipient


class RecipientRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, recipient):
        self.db.add(recipient)
        self.db.commit()
        self.db.refresh(recipient)
        return recipient

    def get_by_id(self, recipient_id: int):
        return self.db.query(Recipient).filter(
            Recipient.id == recipient_id
        ).first()

    def get_all(self):
        return self.db.query(Recipient).all()

    def update(self, recipient):
        self.db.commit()
        self.db.refresh(recipient)
        return recipient

    def delete(self, recipient):
        self.db.delete(recipient)
        self.db.commit()