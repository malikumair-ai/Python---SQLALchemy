from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.payment import Payment
from app.schemas.payment import PaymentCreate, PaymentUpdate


class PaymentService:

    ALLOWED_STATUSES = {
        "pending",
        "paid",
        "failed",
        "refunded",
    }

    @staticmethod
    def create_payment(
        db: Session,
        payment_data: PaymentCreate
    ) -> Payment:

        # -----------------------------------------
        # 1. Check Order
        # -----------------------------------------

        order = db.scalar(
            select(Order).where(
                Order.id == payment_data.order_id
            )
        )

        if not order:
            raise ValueError(
                "Order not found."
            )

        # -----------------------------------------
        # 2. Check Duplicate Payment
        # -----------------------------------------

        existing_payment = db.scalar(
            select(Payment).where(
                Payment.order_id == payment_data.order_id
            )
        )

        if existing_payment:
            raise ValueError(
                "Payment already exists for this order."
            )

        # -----------------------------------------
        # 3. Validate Order Status
        # -----------------------------------------

        if order.status == "cancelled":
            raise ValueError(
                "Payment cannot be created for "
                "a cancelled order."
            )

        # -----------------------------------------
        # 4. Validate Payment Amount
        # -----------------------------------------

        if payment_data.amount != order.total_amount:
            raise ValueError(
                f"Payment amount must match the "
                f"order total. "
                f"Order total: {order.total_amount}, "
                f"Received: {payment_data.amount}"
            )

        # -----------------------------------------
        # 5. Create Payment
        # -----------------------------------------

        payment = Payment(
            order_id=payment_data.order_id,
            payment_date=payment_data.payment_date,
            amount=payment_data.amount,
            status="paid",
        )

        db.add(payment)

        # -----------------------------------------
        # 6. Update Order Status
        # -----------------------------------------

        if order.status == "pending":
            order.status = "confirmed"

        db.commit()
        db.refresh(payment)

        return payment

    @staticmethod
    def get_payment(
        db: Session,
        payment_id: int
    ) -> Payment | None:

        statement = select(Payment).where(
            Payment.id == payment_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_payment_by_order(
        db: Session,
        order_id: int
    ) -> Payment | None:

        statement = select(Payment).where(
            Payment.order_id == order_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_payments(
        db: Session
    ) -> list[Payment]:

        statement = select(Payment).order_by(
            Payment.id
        )

        return list(
            db.scalars(statement).all()
        )

    @staticmethod
    def update_payment(
        db: Session,
        payment_id: int,
        payment_data: PaymentUpdate
    ) -> Payment | None:

        payment = PaymentService.get_payment(
            db,
            payment_id
        )

        if not payment:
            return None

        update_data = payment_data.model_dump(
            exclude_unset=True
        )

        # -----------------------------------------
        # Validate Status
        # -----------------------------------------

        if "status" in update_data:

            status = update_data["status"].lower().strip()

            if status not in PaymentService.ALLOWED_STATUSES:
                raise ValueError(
                    "Invalid payment status. "
                    f"Allowed statuses: "
                    f"{', '.join(sorted(PaymentService.ALLOWED_STATUSES))}"
                )

            update_data["status"] = status

        # -----------------------------------------
        # Validate Amount
        # -----------------------------------------

        if "amount" in update_data:

            order = db.scalar(
                select(Order).where(
                    Order.id == payment.order_id
                )
            )

            if order and update_data["amount"] != order.total_amount:
                raise ValueError(
                    f"Payment amount must match "
                    f"the order total. "
                    f"Order total: {order.total_amount}"
                )

        # -----------------------------------------
        # Refunded Payment
        # -----------------------------------------

        if payment.status == "refunded":
            raise ValueError(
                "A refunded payment cannot be updated."
            )

        # -----------------------------------------
        # Apply Changes
        # -----------------------------------------

        for field, value in update_data.items():
            setattr(payment, field, value)

        db.commit()
        db.refresh(payment)

        return payment

    @staticmethod
    def mark_as_refunded(
        db: Session,
        payment_id: int
    ) -> Payment | None:

        payment = PaymentService.get_payment(
            db,
            payment_id
        )

        if not payment:
            return None

        if payment.status != "paid":
            raise ValueError(
                "Only paid payments can be refunded."
            )

        payment.status = "refunded"

        db.commit()
        db.refresh(payment)

        return payment