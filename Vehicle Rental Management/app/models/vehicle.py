from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.maintenance import Maintenance
    from app.models.rental import Rental

class Vehicle(Base):
    __tablename__ = "vehicles"

    vehicle_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    model: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    features: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    availability: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    rental_rate: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    rentals: Mapped[list["Rental"]] = relationship(
        "Rental",
        back_populates="vehicle"
    )

    maintenance_records: Mapped[list["Maintenance"]] = relationship(
        "Maintenance",
        back_populates="vehicle",
        cascade="all, delete-orphan"
    )