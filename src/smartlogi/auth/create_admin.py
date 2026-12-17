from getpass import getpass

from sqlalchemy import select, func

from ..database.session import SessionLocal
from ..senders.models import Sender
from ..drivers.models import Driver
from ..parcels.models import Parcel
from ..recipients.models import Recipient
from ..zones.models import Zone
from ..delivery_history.models import DeliveryHistory
from .models import User
from .security import hash_password


def main():
    email = input("Admin email: ").strip().lower()

    if not email or "@" not in email:
        print("Invalid email.")
        return

    password = getpass("Admin password (minimum 8 characters): ")
    confirmation = getpass("Confirm password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    if password != confirmation:
        print("Passwords do not match.")
        return

    db = SessionLocal()

    try:
        existing = db.scalar(
            select(User).where(func.lower(User.email) == email)
        )

        if existing:
            print("An account with this email already exists.")
            return

        sender = db.scalar(
            select(Sender).where(func.lower(Sender.email) == email)
        )
        driver = db.scalar(
            select(Driver).where(func.lower(Driver.email) == email)
        )

        if sender or driver:
            print("This email belongs to an existing sender or driver profile.")
            print("Use a separate email for the admin account.")
            return

        admin = User(
            email=email,
            hashed_password=hash_password(password),
            role="admin",
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
