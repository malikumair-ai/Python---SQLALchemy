from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

if TYPE_CHECKING:
    from app.models.patient import Patient
    from app.models.doctor import Doctor
    from app.models.department import Department
    from app.models.medical_record import MedicalRecord

class Appointment(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"), nullable=False)
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id"), nullable=False)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    appointment_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(
        Enum(
            "SCHEDULED",
            "COMPLETED",
            "CANCELLED",
            "NO_SHOW",
            name="appointment_status_enum"
        ),
        nullable=False,
        default="SCHEDULED"
    )
    reason: Mapped[str | None] = mapped_column(String(500), nullable=True)
    patient: Mapped["Patient"] = relationship("Patient", back_populates="appointments")
    doctor: Mapped["Doctor"] = relationship("Doctor", back_populates="appointments")
    department: Mapped["Department"] = relationship("Department", back_populates="appointments")
    medical_record: Mapped["MedicalRecord | None"] = relationship("MedicalRecord", back_populates="appointment", uselist=False)
    