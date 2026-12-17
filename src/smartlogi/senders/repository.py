from sqlalchemy.orm import Session
from .models import Sender


class SenderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, sender):
        self.db.add(sender)
        self.db.commit()
        self.db.refresh(sender)
        return sender

    def get_by_id(self, sender_id: int):
        return self.db.query(Sender).filter(Sender.id == sender_id).first()

    def get_all(self):
        return self.db.query(Sender).all()

    def update(self, sender):
        self.db.commit()
        self.db.refresh(sender)
        return sender

    def delete(self, sender):
        self.db.delete(sender)
        self.db.commit()