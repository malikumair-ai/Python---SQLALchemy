from dataclasses import dataclass
from app.models.doctor import Doctor


@dataclass
class DoctorSchema:
    id: int
    full_name: str
    department_name: str
    specialization: str
    phone: str
    email: str | None

    @classmethod
    def from_model(cls, doctor: Doctor) -> "DoctorSchema":
        return cls(
            id=doctor.id,
            full_name=f"Dr. {doctor.first_name} {doctor.last_name}",
            department_name=doctor.department.name,
            specialization=doctor.specialization,
            phone=doctor.phone,
            email=doctor.email,
        )

    def __str__(self) -> str:
        return (
            f"Doctor ID      : {self.id}\n"
            f"Name           : {self.full_name}\n"
            f"Department     : {self.department_name}\n"
            f"Specialization : {self.specialization}\n"
            f"Phone          : {self.phone}\n"
            f"Email          : {self.email or 'N/A'}"
        )
