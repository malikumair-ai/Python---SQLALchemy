from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.rental import Rental

class Customer(Base):
    __tablename__ = "customers"

    customer_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        unique=True,
        index=True
    )

    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True
    )

    address: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    license: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True
    )

    rentals: Mapped[list["Rental"]] = relationship(
        "Rental",
        back_populates="customer",
        cascade="all, delete-orphan"
    )