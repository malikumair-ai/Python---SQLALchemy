from decimal import Decimal
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.bill import Bill

class BillingService:
    @staticmethod
    def create_bill(
        db: Session,
        patient_id: int,
        appointment_id: int,
        department_id: int,
        total_amount: Decimal,
        description: str | None = None,
    ) -> Bill:

        bill = Bill(
            patient_id=patient_id,
            appointment_id=appointment_id,
            department_id=department_id,
            total_amount=total_amount,
            amount_paid=Decimal("0.00"),
            status="PENDING",
            description=description,
        )

        db.add(bill)
        db.commit()
        db.refresh(bill)
        return bill

    @staticmethod
    def get_bill(db: Session, bill_id: int,) -> Bill | None:
        statement = select(Bill).where(
            Bill.id == bill_id
        )
        return db.scalar(statement)

    @staticmethod
    def get_all_bills(db: Session,) -> list[Bill]:
        statement = select(Bill).order_by(
            Bill.created_at.desc()
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_patient_bills(db: Session, patient_id: int,) -> list[Bill]:
        statement = (
            select(Bill)
            .where(Bill.patient_id == patient_id)
            .order_by(Bill.created_at.desc())
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_unpaid_bills(db: Session,) -> list[Bill]:
        statement = (
            select(Bill)
            .where(Bill.status != "PAID")
            .order_by(Bill.created_at.desc())
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def make_payment(db: Session, bill_id: int, payment_amount: Decimal,) -> Bill | None:
        bill = db.get(Bill, bill_id)
        if not bill:
            return None

        bill.amount_paid += payment_amount
        if bill.amount_paid >= bill.total_amount:
            bill.amount_paid = bill.total_amount
            bill.status = "PAID"

        elif bill.amount_paid > 0:
            bill.status = "PARTIAL"

        else:
            bill.status = "PENDING"

        db.commit()
        db.refresh(bill)
        return bill

    @staticmethod
    def get_remaining_amount(bill: Bill,) -> Decimal:
        return bill.total_amount - bill.amount_paid

    @staticmethod
    def delete_bill(db: Session, bill_id: int,) -> bool:
        bill = db.get(Bill, bill_id)

        if not bill:
            return False

        db.delete(bill)
        db.commit()
        return True