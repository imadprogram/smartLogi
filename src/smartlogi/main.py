from fastapi import FastAPI
from .parcels import routes as parcel_routes
from .senders import routes as sender_routes
from .recipients import routes as recipient_routes
from .drivers import routes as driver_routes
from .zones import routes as zone_routes
from .auth import routes as auth_routes
from .chatbot import routes as chatbot_routes


app = FastAPI()

app.include_router(
    parcel_routes.router,
    prefix="/parcels",
    tags=["Parcels"]
)

app.include_router(
    sender_routes.router,
    prefix="/senders",
    tags=["Senders"]
)

app.include_router(
    recipient_routes.router,
    prefix="/recipients",
    tags=["Recipients"]
)

app.include_router(
    driver_routes.router,
    prefix="/drivers",
    tags=["Drivers"]
)

app.include_router(
    zone_routes.router,
    prefix="/zones",
    tags=["Zones"]
)

app.include_router(
    auth_routes.router,
    prefix="/auth", 
    tags=["Authentication"]
)

app.include_router(
    chatbot_routes.router,
    prefix="/chatbot",
    tags=["Customer Support Chatbot"],
)
