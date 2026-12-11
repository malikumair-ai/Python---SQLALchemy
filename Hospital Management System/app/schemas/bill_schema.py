from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from app.models.bill import Bill


@dataclass
class BillSchema:
    id: int
    patient_name: str
    department_name: str
    description: str | None
    total_amount: Decimal
    amount_paid: Decimal
    remaining_amount: Decimal
    status: str
    created_at: datetime

    @classmethod
    def from_model(cls, bill: Bill) -> "BillSchema":
        return cls(
            id=bill.id,
            patient_name=f"{bill.patient.first_name} {bill.patient.last_name}",
            department_name=bill.department.name,
            description=bill.description,
            total_amount=bill.total_amount,
            amount_paid=bill.amount_paid,
            remaining_amount=bill.total_amount - bill.amount_paid,
            status=bill.status,
            created_at=bill.created_at,
        )

    def __str__(self) -> str:
        return (
            f"Bill ID    : {self.id}\n"
            f"Patient    : {self.patient_name}\n"
            f"Department : {self.department_name}\n"
            f"Description: {self.description or 'N/A'}\n"
            f"Total      : {self.total_amount}\n"
            f"Paid       : {self.amount_paid}\n"
            f"Remaining  : {self.remaining_amount}\n"
            f"Status     : {self.status}\n"
            f"Created At : {self.created_at}"
        )
