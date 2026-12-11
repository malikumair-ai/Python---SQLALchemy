import enum
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.vehicle import Vehicle

class MaintenanceStatus(enum.Enum):
    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

class Maintenance(Base):
    __tablename__ = "maintenance"

    maintenance_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey("vehicles.vehicle_id"),
        nullable=False,
        index=True
    )

    maintenance_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    scheduled_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    completed_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    status: Mapped[MaintenanceStatus] = mapped_column(
        Enum(MaintenanceStatus),
        nullable=False,
        default=MaintenanceStatus.SCHEDULED
    )

    cost: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    vehicle: Mapped["Vehicle"] = relationship(
        "Vehicle",
        back_populates="maintenance_records"
    )