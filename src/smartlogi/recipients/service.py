from .models import Recipient
from .repository import RecipientRepository
from .schemas import RecipientCreate, RecipientUpdate


class RecipientService:
    def __init__(self, repository: RecipientRepository):
        self.repository = repository

    def create(self, data: RecipientCreate):
        recipient = Recipient(**data.model_dump())
        return self.repository.create(recipient)

    def get_by_id(self, recipient_id: int):
        return self.repository.get_by_id(recipient_id)

    def get_all(self):
        return self.repository.get_all()

    def update(self, recipient_id: int, data: RecipientUpdate):
        recipient = self.repository.get_by_id(recipient_id)

        if not recipient:
            return None

        updates = data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(recipient, key, value)

        return self.repository.update(recipient)

    def delete(self, recipient_id: int):
        recipient = self.repository.get_by_id(recipient_id)

        if not recipient:
            return False

        self.repository.delete(recipient)
        return True