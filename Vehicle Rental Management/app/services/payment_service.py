from decimal import Decimal

from sqlalchemy.orm import Session

from app.crud import payment_crud, rental_crud
from app.models.payment import (
    Payment,
    PaymentStatus,
)
from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
)


class PaymentServiceError(Exception):
    pass


def get_total_paid_amount(
    db: Session,
    rental_id: int,
) -> Decimal:

    payments = payment_crud.get_rental_payments(
        db,
        rental_id,
    )

    total = Decimal("0.00")

    for payment in payments:
        if payment.status == PaymentStatus.PAID:
            total += payment.amount

    return total


def create_payment(
    db: Session,
    payment_data: PaymentCreate,
) -> Payment:

    rental = rental_crud.get_rental(
        db,
        payment_data.rental_id,
    )

    if not rental:
        raise PaymentServiceError(
            f"Rental with ID {payment_data.rental_id} was not found."
        )

    already_paid = get_total_paid_amount(
        db,
        rental.rental_id,
    )

    remaining_amount = (
        rental.amount - already_paid
    )

    if payment_data.amount > remaining_amount:
        raise PaymentServiceError(
            f"Payment exceeds remaining rental amount. "
            f"Remaining amount: {remaining_amount}"
        )

    payment = payment_crud.create_payment(
        db,
        payment_data,
    )

    return payment


def get_payment(
    db: Session,
    payment_id: int,
) -> Payment:

    payment = payment_crud.get_payment(
        db,
        payment_id,
    )

    if not payment:
        raise PaymentServiceError(
            f"Payment with ID {payment_id} was not found."
        )

    return payment


def get_all_payments(
    db: Session,
) -> list[Payment]:

    return payment_crud.get_all_payments(db)


def get_rental_payments(
    db: Session,
    rental_id: int,
) -> list[Payment]:

    rental = rental_crud.get_rental(
        db,
        rental_id,
    )

    if not rental:
        raise PaymentServiceError(
            f"Rental with ID {rental_id} was not found."
        )

    return payment_crud.get_rental_payments(
        db,
        rental_id,
    )


def update_payment(
    db: Session,
    payment_id: int,
    payment_data: PaymentUpdate,
) -> Payment:

    payment = get_payment(
        db,
        payment_id,
    )

    if payment.status == PaymentStatus.REFUNDED:
        raise PaymentServiceError(
            "Refunded payment cannot be updated."
        )

    return payment_crud.update_payment(
        db,
        payment,
        payment_data,
    )


def mark_payment_paid(
    db: Session,
    payment_id: int,
) -> Payment:

    payment = get_payment(
        db,
        payment_id,
    )

    if payment.status == PaymentStatus.REFUNDED:
        raise PaymentServiceError(
            "Refunded payment cannot be marked as paid."
        )

    payment.status = PaymentStatus.PAID

    db.commit()
    db.refresh(payment)

    return payment


def refund_payment(
    db: Session,
    payment_id: int,
) -> Payment:

    payment = get_payment(
        db,
        payment_id,
    )

    if payment.status != PaymentStatus.PAID:
        raise PaymentServiceError(
            "Only paid payments can be refunded."
        )

    payment.status = PaymentStatus.REFUNDED

    db.commit()
    db.refresh(payment)

    return payment


def delete_payment(
    db: Session,
    payment_id: int,
) -> None:

    payment = get_payment(
        db,
        payment_id,
    )

    if payment.status == PaymentStatus.PAID:
        raise PaymentServiceError(
            "Paid payment cannot be deleted."
        )

    payment_crud.delete_payment(
        db,
        payment,
    )