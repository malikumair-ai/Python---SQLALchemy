from typing import TYPE_CHECKING
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.doctor import Doctor
    from app.models.staff import Staff
    from app.models.appointment import Appointment
    from app.models.bill import Bill

class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    doctors: Mapped[list["Doctor"]] = relationship("Doctor", back_populates="department")
    staff: Mapped[list["Staff"]] = relationship("Staff", back_populates="department")
    appointments: Mapped[list["Appointment"]] = relationship("Appointment", back_populates="department")
    bills: Mapped[list["Bill"]] = relationship("Bill", back_populates="department")
