from decimal import Decimal, InvalidOperation

from sqlalchemy.orm import Session

from app.models.payment import PaymentStatus
from app.schemas.payment import PaymentCreate, PaymentUpdate
from app.services.payment_service import (
    PaymentServiceError,
    create_payment,
    delete_payment,
    get_all_payments,
    get_payment,
    get_rental_payments,
    mark_payment_paid,
    refund_payment,
    update_payment,
)


def create_payment_cli(db: Session) -> None:
    print("\n========== CREATE PAYMENT ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        amount_input = input(
            "Payment Amount: "
        ).strip()

        amount = Decimal(amount_input)

        payment_method = input(
            "Payment Method: "
        ).strip()

        payment_data = PaymentCreate(
            rental_id=rental_id,
            amount=amount,
            status=PaymentStatus.PENDING,
            payment_method=payment_method,
        )

        payment = create_payment(
            db,
            payment_data,
        )

        print("\nPayment created successfully!")

        print(
            f"Payment ID: {payment.payment_id}"
            f"\nRental ID: {payment.rental_id}"
            f"\nAmount: {payment.amount}"
            f"\nStatus: {payment.status.value}"
            f"\nMethod: {payment.payment_method}"
        )

    except InvalidOperation:
        print("\nPlease enter a valid payment amount.")

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def list_payments_cli(db: Session) -> None:
    print("\n========== ALL PAYMENTS ==========")

    payments = get_all_payments(db)

    if not payments:
        print("No payments found.")
        return

    for payment in payments:
        print(
            f"\nPayment ID: {payment.payment_id}"
            f"\nRental ID: {payment.rental_id}"
            f"\nAmount: {payment.amount}"
            f"\nStatus: {payment.status.value}"
            f"\nMethod: {payment.payment_method}"
            f"\nDate: {payment.payment_date}"
        )

        print("-" * 40)


def get_payment_cli(db: Session) -> None:
    print("\n========== GET PAYMENT ==========")

    try:
        payment_id = int(
            input("Payment ID: ")
        )

        payment = get_payment(
            db,
            payment_id,
        )

        print("\nPayment Found!")

        print(
            f"Payment ID: {payment.payment_id}"
            f"\nRental ID: {payment.rental_id}"
            f"\nAmount: {payment.amount}"
            f"\nStatus: {payment.status.value}"
            f"\nMethod: {payment.payment_method}"
            f"\nDate: {payment.payment_date}"
        )

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid payment ID.")


def list_rental_payments_cli(
    db: Session,
) -> None:

    print("\n========== RENTAL PAYMENTS ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        payments = get_rental_payments(
            db,
            rental_id,
        )

        if not payments:
            print("No payments found for this rental.")
            return

        total_paid = Decimal("0.00")

        for payment in payments:
            print(
                f"\nPayment ID: {payment.payment_id}"
                f"\nAmount: {payment.amount}"
                f"\nStatus: {payment.status.value}"
                f"\nMethod: {payment.payment_method}"
                f"\nDate: {payment.payment_date}"
            )

            if payment.status == PaymentStatus.PAID:
                total_paid += payment.amount

            print("-" * 40)

        print(
            f"\nTotal Paid: {total_paid}"
        )

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def mark_payment_paid_cli(db: Session) -> None:
    print("\n========== MARK PAYMENT AS PAID ==========")

    try:
        payment_id = int(
            input("Payment ID: ")
        )

        payment = mark_payment_paid(
            db,
            payment_id,
        )

        print(
            f"\nPayment {payment.payment_id} "
            "marked as PAID successfully."
        )

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid payment ID.")


def refund_payment_cli(db: Session) -> None:
    print("\n========== REFUND PAYMENT ==========")

    try:
        payment_id = int(
            input("Payment ID: ")
        )

        payment = get_payment(
            db,
            payment_id,
        )

        print(
            f"\nPayment ID: {payment.payment_id}"
            f"\nAmount: {payment.amount}"
            f"\nStatus: {payment.status.value}"
        )

        confirmation = input(
            "Are you sure you want to refund this payment? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Refund cancelled.")
            return

        payment = refund_payment(
            db,
            payment_id,
        )

        print(
            f"\nPayment {payment.payment_id} "
            "refunded successfully."
        )

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid payment ID.")


def update_payment_cli(db: Session) -> None:
    print("\n========== UPDATE PAYMENT ==========")

    try:
        payment_id = int(
            input("Payment ID: ")
        )

        payment = get_payment(
            db,
            payment_id,
        )

        print(
            "\nPress ENTER to keep the existing value."
        )

        amount_input = input(
            f"Amount [{payment.amount}]: "
        ).strip()

        method = input(
            f"Payment Method [{payment.payment_method}]: "
        ).strip()

        amount = None

        if amount_input:
            amount = Decimal(amount_input)

        payment_data = PaymentUpdate(
            amount=amount,
            payment_method=method or None,
        )

        updated_payment = update_payment(
            db,
            payment_id,
            payment_data,
        )

        print("\nPayment updated successfully!")

        print(
            f"Payment ID: {updated_payment.payment_id}"
            f"\nAmount: {updated_payment.amount}"
            f"\nStatus: {updated_payment.status.value}"
            f"\nMethod: {updated_payment.payment_method}"
        )

    except InvalidOperation:
        print("\nPlease enter a valid payment amount.")

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid payment ID.")


def delete_payment_cli(db: Session) -> None:
    print("\n========== DELETE PAYMENT ==========")

    try:
        payment_id = int(
            input("Payment ID: ")
        )

        payment = get_payment(
            db,
            payment_id,
        )

        print(
            f"\nPayment ID: {payment.payment_id}"
            f"\nAmount: {payment.amount}"
            f"\nStatus: {payment.status.value}"
        )

        confirmation = input(
            "Are you sure you want to delete this payment? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Deletion cancelled.")
            return

        delete_payment(
            db,
            payment_id,
        )

        print("Payment deleted successfully.")

    except PaymentServiceError as error:
        print(f"\nPayment Error: {error}")

    except ValueError:
        print("\nPlease enter a valid payment ID.")