from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DeliveryHistoryResponse(BaseModel):
    id: int
    parcel_id: int
    status: str
    note: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
