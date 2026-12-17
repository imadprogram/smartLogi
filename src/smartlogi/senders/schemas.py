from pydantic import BaseModel, ConfigDict, EmailStr


class SenderCreate(BaseModel):
    full_name: str
    phone: str
    email: EmailStr
    address: str


class SenderUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None


class SenderResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    email: EmailStr
    address: str

    model_config = ConfigDict(from_attributes=True)