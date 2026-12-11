from dataclasses import dataclass
from datetime import datetime
from app.models.appointment import Appointment


@dataclass
class AppointmentSchema:
    id: int
    patient_name: str
    doctor_name: str
    department_name: str
    appointment_date: datetime
    status: str
    reason: str | None

    @classmethod
    def from_model(cls, appointment: Appointment) -> "AppointmentSchema":
        return cls(
            id=appointment.id,
            patient_name=f"{appointment.patient.first_name} {appointment.patient.last_name}",
            doctor_name=f"Dr. {appointment.doctor.first_name} {appointment.doctor.last_name}",
            department_name=appointment.department.name,
            appointment_date=appointment.appointment_date,
            status=appointment.status,
            reason=appointment.reason,
        )

    def __str__(self) -> str:
        return (
            f"Appointment ID : {self.id}\n"
            f"Patient        : {self.patient_name}\n"
            f"Doctor         : {self.doctor_name}\n"
            f"Department     : {self.department_name}\n"
            f"Date           : {self.appointment_date}\n"
            f"Status         : {self.status}\n"
            f"Reason         : {self.reason or 'N/A'}"
        )
