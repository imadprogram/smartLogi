from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base import Base


class Parcel(Base):
    __tablename__ = "parcels"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    sender_id: Mapped[int] = mapped_column(ForeignKey("senders.id"))
    recipient_id: Mapped[int] = mapped_column(ForeignKey("recipients.id"))
    zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id"))
    driver_id: Mapped[int | None] = mapped_column(
        ForeignKey("drivers.id"),
        nullable=True,
    )

    weight: Mapped[float] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String, default="pending")
    delivery_proof: Mapped[str | None] = mapped_column(Text, nullable=True)

    sender = relationship("Sender", back_populates="parcels")
    recipient = relationship("Recipient", back_populates="parcels")
    zone = relationship("Zone", back_populates="parcels")
    driver = relationship("Driver", back_populates="parcels")

    delivery_history = relationship(
        "DeliveryHistory",
        back_populates="parcel",
        cascade="all, delete-orphan",
    )
