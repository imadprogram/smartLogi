from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base import Base


class Zone(Base):
    __tablename__ = "zones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String)
    city: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(String)

    drivers = relationship("Driver", back_populates="zone")
    parcels = relationship("Parcel", back_populates="zone")
