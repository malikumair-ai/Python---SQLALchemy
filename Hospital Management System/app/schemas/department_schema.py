from dataclasses import dataclass
from app.models.department import Department


@dataclass
class DepartmentSchema:
    id: int
    name: str
    description: str | None

    @classmethod
    def from_model(cls, department: Department) -> "DepartmentSchema":
        return cls(
            id=department.id,
            name=department.name,
            description=department.description,
        )

    def __str__(self) -> str:
        return (
            f"Department ID : {self.id}\n"
            f"Name          : {self.name}\n"
            f"Description   : {self.description or 'N/A'}"
        )
