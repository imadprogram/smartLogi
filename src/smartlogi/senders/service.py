from .models import Sender
from .repository import SenderRepository
from .schemas import SenderCreate, SenderUpdate


class SenderService:
    def __init__(self, repository: SenderRepository):
        self.repository = repository

    def create(self, data: SenderCreate):
        sender = Sender(**data.model_dump())
        return self.repository.create(sender)

    def get_by_id(self, sender_id: int):
        return self.repository.get_by_id(sender_id)

    def get_all(self):
        return self.repository.get_all()

    def update(self, sender_id: int, data: SenderUpdate):
        sender = self.repository.get_by_id(sender_id)

        if not sender:
            return None

        updates = data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(sender, key, value)

        return self.repository.update(sender)

    def delete(self, sender_id: int):
        sender = self.repository.get_by_id(sender_id)

        if not sender:
            return False

        self.repository.delete(sender)
        return True