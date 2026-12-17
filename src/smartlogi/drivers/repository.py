from sqlalchemy.orm import Session
from .models import Driver


class DriverRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, driver):
        self.db.add(driver)
        self.db.commit()
        self.db.refresh(driver)
        return driver

    def get_by_id(self, driver_id: int):
        return self.db.query(Driver).filter(
            Driver.id == driver_id
        ).first()

    def get_all(self):
        return self.db.query(Driver).all()

    def update(self, driver):
        self.db.commit()
        self.db.refresh(driver)
        return driver

    def delete(self, driver):
        self.db.delete(driver)
        self.db.commit()