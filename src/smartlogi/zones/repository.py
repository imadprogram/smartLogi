from sqlalchemy.orm import Session
from .models import Zone


class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, zone):
        self.db.add(zone)
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def get_by_id(self, zone_id: int):
        return self.db.query(Zone).filter(Zone.id == zone_id).first()

    def get_all(self):
        return self.db.query(Zone).all()

    def update(self, zone):
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def delete(self, zone):
        self.db.delete(zone)
        self.db.commit()
