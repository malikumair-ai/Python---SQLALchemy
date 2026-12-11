from dataclasses import dataclass
from datetime import datetime
from app.models.staff import Staff


@dataclass
class StaffSchema:
    id: int
    full_name: str
    department_name: str
    specialization: str | None
    phone: str
    email: str | None
    login_time: datetime | None
    logout_time: datetime | None

    @classmethod
    def from_model(cls, staff: Staff) -> "StaffSchema":
        return cls(
            id=staff.id,
            full_name=f"{staff.first_name} {staff.last_name}",
            department_name=staff.department.name,
            specialization=staff.specialization,
            phone=staff.phone,
            email=staff.email,
            login_time=staff.login_time,
            logout_time=staff.logout_time,
        )

    def __str__(self) -> str:
        return (
            f"Staff ID       : {self.id}\n"
            f"Name           : {self.full_name}\n"
            f"Department     : {self.department_name}\n"
            f"Specialization : {self.specialization or 'N/A'}\n"
            f"Phone          : {self.phone}\n"
            f"Email          : {self.email or 'N/A'}\n"
            f"Login Time     : {self.login_time or 'Not logged in'}\n"
            f"Logout Time    : {self.logout_time or 'N/A'}"
        )
