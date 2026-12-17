from fastapi import HTTPException
from sqlalchemy.orm import Session

from ..auth.dependencies import check_parcel_access
from ..parcels import repository as parcel_repository
from .llm_client import generate_answer
from .schemas import ChatRequest


async def chat_with_customer(db: Session, user, data: ChatRequest):
    parcel_context = (
        "No parcel was selected. Answer general questions without "
        "guessing company-specific policies."
    )

    if data.parcel_id is not None:
        parcel = parcel_repository.get_parcel_by_id(db, data.parcel_id)

        if not parcel:
            raise HTTPException(status_code=404, detail="Parcel not found")

        check_parcel_access(parcel, user)

        parcel_context = (
            f"Parcel ID: {parcel.id}\n"
            f"Current status: {parcel.status}\n"
            f"Weight: {parcel.weight} kg\n"
            f"Zone ID: {parcel.zone_id}\n"
            f"Assigned driver ID: {parcel.driver_id or 'Not assigned'}"
        )

    prompt = (
        f"Customer message: {data.message}\n\n"
        f"Verified parcel information:\n{parcel_context}"
    )

    answer = await generate_answer(prompt)

    return {
        "answer": answer,
        "parcel_id": data.parcel_id,
    }
