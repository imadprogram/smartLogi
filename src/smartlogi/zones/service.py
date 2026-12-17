from .models import Zone
from .repository import ZoneRepository
from .schemas import ZoneCreate, ZoneUpdate


class ZoneService:
    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    def create(self, data: ZoneCreate):
        zone = Zone(**data.model_dump())
        return self.repository.create(zone)

    def get_by_id(self, zone_id: int):
        return self.repository.get_by_id(zone_id)

    def get_all(self):
        return self.repository.get_all()

    def update(self, zone_id: int, data: ZoneUpdate):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            return None

        updates = data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(zone, key, value)

        return self.repository.update(zone)

    def delete(self, zone_id: int):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            return False

        self.repository.delete(zone)
        return True
