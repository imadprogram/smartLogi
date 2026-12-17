from pydantic import BaseModel, ConfigDict


class ZoneCreate(BaseModel):
    name: str
    city: str
    description: str


class ZoneUpdate(BaseModel):
    name: str | None = None
    city: str | None = None
    description: str | None = None


class ZoneResponse(BaseModel):
    id: int
    name: str
    city: str
    description: str

    model_config = ConfigDict(from_attributes=True)
