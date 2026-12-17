import httpx
from fastapi import HTTPException

from ..database.session import settings


MODEL = "gemini-3.5-flash-lite"

API_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)


async def generate_answer(prompt: str) -> str:
    api_key = settings.GEMINI_API_KEY

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY was not loaded from .env",
        )

    payload = {
        "systemInstruction": {
            "parts": [{
                "text": (
                    "You are SmartLogi's customer-support assistant. "
                    "Be polite, concise, and helpful. Use only the parcel "
                    "information provided. Never invent tracking updates, "
                    "prices, refund decisions, or company policies."
                )
            }]
        },
        "contents": [
            {"role": "user", "parts": [{"text": prompt}]}
        ],
        "generationConfig": {
            "maxOutputTokens": 500,
        },
    }

    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                API_URL,
                headers={"x-goog-api-key": api_key},
                json=payload,
            )
            response.raise_for_status()
            result = response.json()

    except httpx.HTTPStatusError as error:
        print("Gemini HTTP status:", error.response.status_code)
        print("Gemini response:", error.response.text[:1500])
        raise HTTPException(
            status_code=502,
            detail=f"Gemini API returned HTTP {error.response.status_code}.",
        )

    except httpx.RequestError as error:
        print("Gemini connection error:", repr(error))
        raise HTTPException(
            status_code=502,
            detail="Could not connect to Gemini.",
        )

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError):
        print("Unexpected Gemini response:", result)
        raise HTTPException(
            status_code=502,
            detail="Gemini returned an unexpected response.",
        )
