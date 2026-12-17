"""add model relationships

Revision ID: f10472c07c0e
Revises: d969aa5620b5
Create Date: 2026-12-17 14:34:14.358086
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


revision: str = "f10472c07c0e"
down_revision: Union[str, Sequence[str], None] = "d969aa5620b5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_foreign_key(
        "fk_drivers_zone_id_zones",
        "drivers", "zones", ["zone_id"], ["id"]
    )

    op.add_column(
        "parcels",
        sa.Column("driver_id", sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        "fk_parcels_driver_id_drivers",
        "parcels", "drivers", ["driver_id"], ["id"]
    )

    op.create_foreign_key(
        "fk_parcels_recipient_id_recipients",
        "parcels", "recipients", ["recipient_id"], ["id"]
    )

    op.create_foreign_key(
        "fk_parcels_zone_id_zones",
        "parcels", "zones", ["zone_id"], ["id"]
    )

    op.create_foreign_key(
        "fk_parcels_sender_id_senders",
        "parcels", "senders", ["sender_id"], ["id"]
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_parcels_sender_id_senders", "parcels", type_="foreignkey"
    )
    op.drop_constraint(
        "fk_parcels_zone_id_zones", "parcels", type_="foreignkey"
    )
    op.drop_constraint(
        "fk_parcels_recipient_id_recipients", "parcels", type_="foreignkey"
    )
    op.drop_constraint(
        "fk_parcels_driver_id_drivers", "parcels", type_="foreignkey"
    )

    op.drop_column("parcels", "driver_id")

    op.drop_constraint(
        "fk_drivers_zone_id_zones", "drivers", type_="foreignkey"
    )