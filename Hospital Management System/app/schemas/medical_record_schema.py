from dataclasses import dataclass
from datetime import datetime
from app.models.medical_record import MedicalRecord


@dataclass
class MedicalRecordSchema:
    id: int
    patient_name: str
    doctor_name: str
    diagnosis: str
    treatment: str | None
    plan: str | None
    medication: str | None
    notes: str | None
    created_at: datetime

    @classmethod
    def from_model(cls, record: MedicalRecord) -> "MedicalRecordSchema":
        return cls(
            id=record.id,
            patient_name=f"{record.patient.first_name} {record.patient.last_name}",
            doctor_name=f"Dr. {record.doctor.first_name} {record.doctor.last_name}",
            diagnosis=record.diagnosis,
            treatment=record.treatment,
            plan=record.plan,
            medication=record.medication,
            notes=record.notes,
            created_at=record.created_at,
        )

    def __str__(self) -> str:
        return (
            f"Record ID  : {self.id}\n"
            f"Patient    : {self.patient_name}\n"
            f"Doctor     : {self.doctor_name}\n"
            f"Diagnosis  : {self.diagnosis}\n"
            f"Treatment  : {self.treatment or 'N/A'}\n"
            f"Plan       : {self.plan or 'N/A'}\n"
            f"Medication : {self.medication or 'N/A'}\n"
            f"Notes      : {self.notes or 'N/A'}\n"
            f"Created At : {self.created_at}"
        )
