from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.department import Department
    from app.models.appointment import Appointment
    from app.models.medical_record import MedicalRecord

class Doctor(Base):
    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    specialization: Mapped[str] = mapped_column(String(150), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str | None] = mapped_column(String(150), unique=True, nullable=True)
    department: Mapped["Department"] = relationship("Department", back_populates="doctors")
    appointments: Mapped[list["Appointment"]] = relationship("Appointment", back_populates="doctor")
    medical_records: Mapped[list["MedicalRecord"]] = relationship("MedicalRecord", back_populates="doctor")
    