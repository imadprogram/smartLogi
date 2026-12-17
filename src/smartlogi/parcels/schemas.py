from pydantic import BaseModel, ConfigDict


class ParcelCreate(BaseModel):
    sender_id: int
    recipient_id: int
    zone_id: int
    weight: float
    driver_id: int | None = None


class ParcelUpdate(BaseModel):
    sender_id: int | None = None
    recipient_id: int | None = None
    zone_id: int | None = None
    driver_id: int | None = None
    weight: float | None = None
    status: str | None = None
    delivery_proof: str | None = None

    # Used for the history entry when the status changes.
    history_note: str | None = None


class ParcelResponse(BaseModel):
    id: int
    sender_id: int
    recipient_id: int
    zone_id: int
    driver_id: int | None
    weight: float
    status: str
    delivery_proof: str | None

    model_config = ConfigDict(from_attributes=True)
