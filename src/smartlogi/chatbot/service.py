from fastapi import HTTPException
from sqlalchemy.orm import Session

from ..auth.dependencies import check_parcel_access
from ..parcels import repository as parcel_repository
from ..delivery_history import service as history_service
from .llm_client import generate_answer
from .schemas import ChatRequest


async def chat_with_customer(db: Session, user, data: ChatRequest):
    parcel_context = (
        "No parcel was selected. Answer general questions without "
        "inventing company-specific information. Ask for a parcel ID "
        "if the customer wants tracking information."
    )

    if data.parcel_id is not None:
        parcel = parcel_repository.get_parcel_by_id(db, data.parcel_id)

        if not parcel:
            raise HTTPException(
                status_code=404,
                detail="Parcel not found",
            )

        check_parcel_access(parcel, user)

        history = history_service.get_parcel_history(
            db,
            parcel.id,
        )

        history_text = "\n".join(
            [
                (
                    f"- Status: {item.status}; "
                    f"Date: {item.created_at.isoformat()}; "
                    f"Note: {item.note or 'No additional note'}"
                )
                for item in history[-10:]
            ]
        )

        parcel_context = (
            f"Parcel ID: {parcel.id}\n"
            f"Current status: {parcel.status}\n"
            f"Weight: {parcel.weight} kg\n"
            f"Zone ID: {parcel.zone_id}\n"
            f"Delivery history (oldest first):\n"
            f"{history_text or 'No history available.'}"
        )

    prompt = (
        f"Customer message:\n{data.message}\n\n"
        f"Verified parcel information:\n{parcel_context}\n\n"
        "Answer the customer's question using the verified information. "
        "Explain the latest status and relevant previous updates when "
        "asked about tracking. Never invent dates, locations, or updates. "
        "If the information is insufficient, say so."
    )

    answer = await generate_answer(prompt)

    return {
        "answer": answer,
        "parcel_id": data.parcel_id,
    }
