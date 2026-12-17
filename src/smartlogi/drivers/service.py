from .models import Driver
from .repository import DriverRepository
from .schemas import DriverCreate, DriverUpdate


class DriverService:
    def __init__(self, repository: DriverRepository):
        self.repository = repository

    def create(self, data: DriverCreate):
        driver = Driver(**data.model_dump())
        return self.repository.create(driver)

    def get_by_id(self, driver_id: int):
        return self.repository.get_by_id(driver_id)

    def get_all(self):
        return self.repository.get_all()

    def update(self, driver_id: int, data: DriverUpdate):
        driver = self.repository.get_by_id(driver_id)

        if not driver:
            return None

        updates = data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(driver, key, value)

        return self.repository.update(driver)

    def delete(self, driver_id: int):
        driver = self.repository.get_by_id(driver_id)

        if not driver:
            return False

        self.repository.delete(driver)
        return True