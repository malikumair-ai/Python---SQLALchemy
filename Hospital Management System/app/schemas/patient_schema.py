from dataclasses import dataclass
from datetime import date
from app.models.patient import Patient


@dataclass
class PatientSchema:
    id: int
    full_name: str
    address: str | None
    phone: str
    email: str | None
    gender: str
    date_of_birth: date

    @classmethod
    def from_model(cls, patient: Patient) -> "PatientSchema":
        return cls(
            id=patient.id,
            full_name=f"{patient.first_name} {patient.last_name}",
            address=patient.address,
            phone=patient.phone,
            email=patient.email,
            gender=patient.gender,
            date_of_birth=patient.date_of_birth,
        )

    def __str__(self) -> str:
        return (
            f"Patient ID    : {self.id}\n"
            f"Name          : {self.full_name}\n"
            f"Address       : {self.address or 'N/A'}\n"
            f"Phone         : {self.phone}\n"
            f"Email         : {self.email or 'N/A'}\n"
            f"Gender        : {self.gender}\n"
            f"Date of Birth : {self.date_of_birth}"
        )
