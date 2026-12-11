from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.shipping import Shipping
from app.schemas.shipping import ShippingCreate, ShippingUpdate


class ShippingService:

    ALLOWED_STATUSES = {
        "pending",
        "shipped",
        "in_transit",
        "delivered",
        "cancelled",
    }

    @staticmethod
    def create_shipping(
        db: Session,
        shipping_data: ShippingCreate
    ) -> Shipping:

        # Check whether order exists
        order = db.scalar(
            select(Order).where(
                Order.id == shipping_data.order_id
            )
        )

        if not order:
            raise ValueError(
                "Order not found."
            )

        # One order can have only one shipment
        existing_shipping = db.scalar(
            select(Shipping).where(
                Shipping.order_id == shipping_data.order_id
            )
        )

        if existing_shipping:
            raise ValueError(
                "Shipping already exists for this order."
            )

        # Cancelled orders cannot be shipped
        if order.status == "cancelled":
            raise ValueError(
                "A cancelled order cannot be shipped."
            )

        shipping = Shipping(
            order_id=shipping_data.order_id,
            address=shipping_data.address,
            delivery_date=shipping_data.delivery_date,
            status="pending",
        )

        db.add(shipping)
        db.commit()
        db.refresh(shipping)

        return shipping

    @staticmethod
    def get_shipping(
        db: Session,
        shipping_id: int
    ) -> Shipping | None:

        statement = select(Shipping).where(
            Shipping.id == shipping_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_shipping_by_order(
        db: Session,
        order_id: int
    ) -> Shipping | None:

        statement = select(Shipping).where(
            Shipping.order_id == order_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_shipping(
        db: Session
    ) -> list[Shipping]:

        statement = select(Shipping).order_by(
            Shipping.id
        )

        return list(
            db.scalars(statement).all()
        )

    @staticmethod
    def update_shipping(
        db: Session,
        shipping_id: int,
        shipping_data: ShippingUpdate
    ) -> Shipping | None:

        shipping = ShippingService.get_shipping(
            db,
            shipping_id
        )

        if not shipping:
            return None

        update_data = shipping_data.model_dump(
            exclude_unset=True
        )

        # Validate status
        if "status" in update_data:

            status = update_data["status"].lower().strip()

            if status not in ShippingService.ALLOWED_STATUSES:
                raise ValueError(
                    "Invalid shipping status. "
                    f"Allowed statuses: "
                    f"{', '.join(sorted(ShippingService.ALLOWED_STATUSES))}"
                )

            update_data["status"] = status

        # Delivered shipment should not be changed
        if shipping.status == "delivered":
            raise ValueError(
                "A delivered shipment cannot be updated."
            )

        # Cancelled shipment should not be changed
        if shipping.status == "cancelled":
            raise ValueError(
                "A cancelled shipment cannot be updated."
            )

        for field, value in update_data.items():
            setattr(shipping, field, value)

        db.commit()
        db.refresh(shipping)

        return shipping

    @staticmethod
    def update_shipping_status(
        db: Session,
        shipping_id: int,
        status: str
    ) -> Shipping | None:

        shipping = ShippingService.get_shipping(
            db,
            shipping_id
        )

        if not shipping:
            return None

        status = status.lower().strip()

        if status not in ShippingService.ALLOWED_STATUSES:
            raise ValueError(
                "Invalid shipping status. "
                f"Allowed statuses: "
                f"{', '.join(sorted(ShippingService.ALLOWED_STATUSES))}"
            )

        if shipping.status == "delivered":
            raise ValueError(
                "A delivered shipment cannot be updated."
            )

        if shipping.status == "cancelled":
            raise ValueError(
                "A cancelled shipment cannot be updated."
            )

        shipping.status = status

        db.commit()
        db.refresh(shipping)

        return shipping

    @staticmethod
    def delete_shipping(
        db: Session,
        shipping_id: int
    ) -> bool:

        shipping = ShippingService.get_shipping(
            db,
            shipping_id
        )

        if not shipping:
            return False

        if shipping.status == "delivered":
            raise ValueError(
                "A delivered shipment cannot be deleted."
            )

        db.delete(shipping)
        db.commit()

        return True