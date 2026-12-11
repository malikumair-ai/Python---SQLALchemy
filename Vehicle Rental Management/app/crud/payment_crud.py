from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.payment import Payment, PaymentStatus
from app.schemas.payment import PaymentCreate, PaymentUpdate


def create_payment(
    db: Session,
    payment_data: PaymentCreate,
) -> Payment:

    payment = Payment(
        rental_id=payment_data.rental_id,
        amount=payment_data.amount,
        status=payment_data.status,
        payment_method=payment_data.payment_method,
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment


def get_payment(
    db: Session,
    payment_id: int,
) -> Payment | None:

    return db.get(Payment, payment_id)


def get_all_payments(
    db: Session,
) -> list[Payment]:

    statement = select(Payment).order_by(Payment.payment_id)

    return list(db.scalars(statement).all())


def get_rental_payments(
    db: Session,
    rental_id: int,
) -> list[Payment]:

    statement = (
        select(Payment)
        .where(Payment.rental_id == rental_id)
        .order_by(Payment.payment_date.desc())
    )

    return list(db.scalars(statement).all())


def get_paid_payments(
    db: Session,
) -> list[Payment]:

    statement = (
        select(Payment)
        .where(Payment.status == PaymentStatus.PAID)
        .order_by(Payment.payment_date.desc())
    )

    return list(db.scalars(statement).all())


def update_payment(
    db: Session,
    payment: Payment,
    payment_data: PaymentUpdate,
) -> Payment:

    update_data = payment_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(payment, field, value)

    db.commit()
    db.refresh(payment)

    return payment


def delete_payment(
    db: Session,
    payment: Payment,
) -> None:

    db.delete(payment)
    db.commit()