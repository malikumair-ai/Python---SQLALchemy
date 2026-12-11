import enum
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.customer import Customer
    from app.models.payment import Payment
    from app.models.vehicle import Vehicle

class RentalStatus(enum.Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

class Rental(Base):
    __tablename__ = "rentals"

    rental_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.customer_id"),
        nullable=False,
        index=True
    )

    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey("vehicles.vehicle_id"),
        nullable=False,
        index=True
    )

    start_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    end_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    pickup_location: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    drop_location: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    status: Mapped[RentalStatus] = mapped_column(
        Enum(RentalStatus),
        nullable=False,
        default=RentalStatus.PENDING
    )

    customer: Mapped["Customer"] = relationship(
        "Customer",
        back_populates="rentals"
    )

    vehicle: Mapped["Vehicle"] = relationship(
        "Vehicle",
        back_populates="rentals"
    )

    payments: Mapped[list["Payment"]] = relationship(
        "Payment",
        back_populates="rental",
        cascade="all, delete-orphan"
    )