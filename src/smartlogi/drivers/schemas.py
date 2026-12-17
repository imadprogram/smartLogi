from pydantic import BaseModel, ConfigDict, EmailStr


class DriverCreate(BaseModel):
    full_name: str
    phone: str
    email: EmailStr
    vehicle_type: str
    zone_id: int


class DriverUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    vehicle_type: str | None = None
    zone_id: int | None = None
    is_available: bool | None = None


class DriverResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    email: EmailStr
    vehicle_type: str
    zone_id: int
    is_available: bool

    model_config = ConfigDict(from_attributes=True)