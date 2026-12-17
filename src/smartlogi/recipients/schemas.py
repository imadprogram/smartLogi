from pydantic import BaseModel, ConfigDict, EmailStr


class RecipientCreate(BaseModel):
    full_name: str
    phone: str
    email: EmailStr
    address: str


class RecipientUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None


class RecipientResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    email: EmailStr
    address: str

    model_config = ConfigDict(from_attributes=True)