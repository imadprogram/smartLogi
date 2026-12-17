from sqlalchemy import String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base import Base


class Driver(Base):
    __tablename__ = "drivers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String)
    phone: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    vehicle_type: Mapped[str] = mapped_column(String)

    zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id"))
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)

    zone = relationship("Zone", back_populates="drivers")
    parcels = relationship("Parcel", back_populates="driver")
