from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.customer import Customer
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.schemas.order import OrderCreate


class OrderService:

    @staticmethod
    def create_order(
        db: Session,
        order_data: OrderCreate
    ) -> Order:

        try:
            # -----------------------------------------
            # 1. Validate Customer
            # -----------------------------------------

            customer = db.scalar(
                select(Customer).where(
                    Customer.id == order_data.customer_id
                )
            )

            if not customer:
                raise ValueError(
                    "Customer not found."
                )

            # -----------------------------------------
            # 2. Validate Order Items
            # -----------------------------------------

            if not order_data.items:
                raise ValueError(
                    "Order must contain at least one product."
                )

            product_ids = [
                item.product_id
                for item in order_data.items
            ]

            # Prevent duplicate product IDs
            if len(product_ids) != len(set(product_ids)):
                raise ValueError(
                    "The same product cannot be added "
                    "multiple times to one order."
                )

            # -----------------------------------------
            # 3. Fetch Products
            # -----------------------------------------

            products = db.scalars(
                select(Product)
                .where(Product.id.in_(product_ids))
                .with_for_update()
            ).all()

            products_by_id = {
                product.id: product
                for product in products
            }

            # -----------------------------------------
            # 4. Validate Products + Stock
            # -----------------------------------------

            for item in order_data.items:

                product = products_by_id.get(
                    item.product_id
                )

                if not product:
                    raise ValueError(
                        f"Product with ID "
                        f"{item.product_id} not found."
                    )

                if product.quantity < item.quantity:
                    raise ValueError(
                        f"Insufficient stock for "
                        f"'{product.name}'. "
                        f"Available: {product.quantity}, "
                        f"Requested: {item.quantity}"
                    )

            # -----------------------------------------
            # 5. Calculate Total
            # -----------------------------------------

            total_amount = Decimal("0.00")

            for item in order_data.items:

                product = products_by_id[
                    item.product_id
                ]

                item_total = (
                    product.price * item.quantity
                )

                total_amount += item_total

            # -----------------------------------------
            # 6. Create Order
            # -----------------------------------------

            order = Order(
                customer_id=order_data.customer_id,
                status="pending",
                total_amount=total_amount,
            )

            db.add(order)

            # Flush so order.id becomes available
            db.flush()

            # -----------------------------------------
            # 7. Create Order Items
            # -----------------------------------------

            for item in order_data.items:

                product = products_by_id[
                    item.product_id
                ]

                order_item = OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    quantity=item.quantity,
                    unit_price=product.price,
                )

                db.add(order_item)

                # -------------------------------------
                # 8. Reduce Inventory
                # -------------------------------------

                product.quantity -= item.quantity

            # -----------------------------------------
            # 9. Commit Transaction
            # -----------------------------------------

            db.commit()

            # -----------------------------------------
            # 10. Reload Order with Items
            # -----------------------------------------

            statement = (
                select(Order)
                .options(
                    selectinload(Order.items)
                )
                .where(Order.id == order.id)
            )

            created_order = db.scalar(statement)

            return created_order

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_order(
        db: Session,
        order_id: int
    ) -> Order | None:

        statement = (
            select(Order)
            .options(
                selectinload(Order.items)
            )
            .where(Order.id == order_id)
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_orders(
        db: Session
    ) -> list[Order]:

        statement = (
            select(Order)
            .options(
                selectinload(Order.items)
            )
            .order_by(Order.id)
        )

        return list(
            db.scalars(statement).unique().all()
        )

    @staticmethod
    def get_customer_orders(
        db: Session,
        customer_id: int
    ) -> list[Order]:

        customer = db.scalar(
            select(Customer).where(
                Customer.id == customer_id
            )
        )

        if not customer:
            raise ValueError(
                "Customer not found."
            )

        statement = (
            select(Order)
            .options(
                selectinload(Order.items)
            )
            .where(
                Order.customer_id == customer_id
            )
            .order_by(Order.id.desc())
        )

        return list(
            db.scalars(statement).unique().all()
        )

    @staticmethod
    def update_order_status(
        db: Session,
        order_id: int,
        status: str
    ) -> Order | None:

        order = OrderService.get_order(
            db,
            order_id
        )

        if not order:
            return None

        allowed_statuses = {
            "pending",
            "confirmed",
            "processing",
            "shipped",
            "delivered",
            "cancelled",
        }

        status = status.lower().strip()

        if status not in allowed_statuses:
            raise ValueError(
                "Invalid order status. "
                f"Allowed statuses: "
                f"{', '.join(sorted(allowed_statuses))}"
            )

        if order.status == "delivered":
            raise ValueError(
                "A delivered order cannot be updated."
            )

        if order.status == "cancelled":
            raise ValueError(
                "A cancelled order cannot be updated."
            )

        order.status = status

        db.commit()
        db.refresh(order)

        return order

    @staticmethod
    def cancel_order(
        db: Session,
        order_id: int
    ) -> Order | None:

        try:
            statement = (
                select(Order)
                .options(
                    selectinload(Order.items)
                )
                .where(Order.id == order_id)
                .with_for_update()
            )

            order = db.scalar(statement)

            if not order:
                return None

            if order.status == "delivered":
                raise ValueError(
                    "A delivered order cannot be cancelled."
                )

            if order.status == "cancelled":
                raise ValueError(
                    "Order is already cancelled."
                )

            # Restore inventory
            for item in order.items:

                product = db.scalar(
                    select(Product)
                    .where(
                        Product.id == item.product_id
                    )
                    .with_for_update()
                )

                if product:
                    product.quantity += item.quantity

            order.status = "cancelled"

            db.commit()
            db.refresh(order)

            return order

        except Exception:
            db.rollback()
            raise