from typing import TYPE_CHECKING
from sqlalchemy import String, Date, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.appointment import Appointment
    from app.models.medical_record import MedicalRecord
    from app.models.bill import Bill

class Patient(Base):
    __tablename__ = "patients"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str | None] = mapped_column(String(150), unique=True, nullable=True)
    gender: Mapped[str] = mapped_column(
        Enum(
            "MALE",
            "FEMALE",
            "OTHER",
            name="gender_enum"
        ),
        nullable=False
    )
    date_of_birth: Mapped[Date] = mapped_column(Date, nullable=False)
    appointments: Mapped[list["Appointment"]] = relationship("Appointment", back_populates="patient")
    medical_records: Mapped[list["MedicalRecord"]] = relationship("MedicalRecord", back_populates="patient")
    bills: Mapped[list["Bill"]] = relationship("Bill", back_populates="patient")
    