from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.order import Order, OrderItem
from app.models.payment import Payment
from app.models.product import Product
from app.models.shipping import Shipping


class ReportService:

    @staticmethod
    def get_dashboard_summary(
        db: Session
    ) -> dict:

        total_products = db.scalar(
            select(func.count(Product.id))
        ) or 0

        total_customers = db.scalar(
            select(func.count(Customer.id))
        ) or 0

        total_orders = db.scalar(
            select(func.count(Order.id))
        ) or 0

        total_revenue = db.scalar(
            select(func.coalesce(func.sum(Order.total_amount), 0))
            .where(Order.status != "cancelled")
        ) or Decimal("0.00")

        total_paid = db.scalar(
            select(func.coalesce(func.sum(Payment.amount), 0))
            .where(Payment.status == "paid")
        ) or Decimal("0.00")

        return {
            "total_products": total_products,
            "total_customers": total_customers,
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "total_paid": total_paid,
        }

    @staticmethod
    def get_sales_report(
        db: Session
    ) -> dict:

        total_orders = db.scalar(
            select(func.count(Order.id))
            .where(Order.status != "cancelled")
        ) or 0

        total_sales = db.scalar(
            select(func.coalesce(func.sum(Order.total_amount), 0))
            .where(Order.status != "cancelled")
        ) or Decimal("0.00")

        average_order_value = (
            total_sales / total_orders
            if total_orders > 0
            else Decimal("0.00")
        )

        return {
            "total_orders": total_orders,
            "total_sales": total_sales,
            "average_order_value": average_order_value,
        }

    @staticmethod
    def get_order_status_report(
        db: Session
    ) -> list[dict]:

        statement = (
            select(
                Order.status,
                func.count(Order.id).label("order_count")
            )
            .group_by(Order.status)
            .order_by(Order.status)
        )

        results = db.execute(statement).all()

        return [
            {
                "status": status,
                "order_count": order_count,
            }
            for status, order_count in results
        ]

    @staticmethod
    def get_low_stock_report(
        db: Session,
        threshold: int = 5
    ) -> list[Product]:

        if threshold < 0:
            raise ValueError(
                "Threshold cannot be negative."
            )

        statement = (
            select(Product)
            .where(Product.quantity <= threshold)
            .order_by(Product.quantity, Product.name)
        )

        return list(
            db.scalars(statement).all()
        )

    @staticmethod
    def get_out_of_stock_products(
        db: Session
    ) -> list[Product]:

        statement = (
            select(Product)
            .where(Product.quantity == 0)
            .order_by(Product.name)
        )

        return list(
            db.scalars(statement).all()
        )

    @staticmethod
    def get_best_selling_products(
        db: Session,
        limit: int = 10
    ) -> list[dict]:

        statement = (
            select(
                Product.id,
                Product.name,
                func.sum(
                    OrderItem.quantity
                ).label("total_quantity_sold")
            )
            .join(
                OrderItem,
                OrderItem.product_id == Product.id
            )
            .join(
                Order,
                Order.id == OrderItem.order_id
            )
            .where(
                Order.status != "cancelled"
            )
            .group_by(
                Product.id,
                Product.name
            )
            .order_by(
                func.sum(
                    OrderItem.quantity
                ).desc()
            )
            .limit(limit)
        )

        results = db.execute(statement).all()

        return [
            {
                "product_id": product_id,
                "product_name": product_name,
                "total_quantity_sold": total_quantity_sold,
            }
            for (
                product_id,
                product_name,
                total_quantity_sold
            ) in results
        ]

    @staticmethod
    def get_customer_purchase_report(
        db: Session
    ) -> list[dict]:

        statement = (
            select(
                Customer.id,
                Customer.name,
                Customer.email,
                func.count(Order.id).label(
                    "total_orders"
                ),
                func.coalesce(
                    func.sum(Order.total_amount),
                    0
                ).label(
                    "total_spent"
                ),
            )
            .join(
                Order,
                Order.customer_id == Customer.id
            )
            .where(
                Order.status != "cancelled"
            )
            .group_by(
                Customer.id,
                Customer.name,
                Customer.email
            )
            .order_by(
                func.sum(Order.total_amount).desc()
            )
        )

        results = db.execute(statement).all()

        return [
            {
                "customer_id": customer_id,
                "customer_name": customer_name,
                "email": email,
                "total_orders": total_orders,
                "total_spent": total_spent,
            }
            for (
                customer_id,
                customer_name,
                email,
                total_orders,
                total_spent,
            ) in results
        ]

    @staticmethod
    def get_shipping_report(
        db: Session
    ) -> list[dict]:

        statement = (
            select(
                Shipping.status,
                func.count(Shipping.id).label(
                    "shipment_count"
                )
            )
            .group_by(Shipping.status)
            .order_by(Shipping.status)
        )

        results = db.execute(statement).all()

        return [
            {
                "status": status,
                "shipment_count": shipment_count,
            }
            for status, shipment_count in results
        ]

    @staticmethod
    def get_payment_report(
        db: Session
    ) -> list[dict]:

        statement = (
            select(
                Payment.status,
                func.count(Payment.id).label(
                    "payment_count"
                ),
                func.coalesce(
                    func.sum(Payment.amount),
                    0
                ).label(
                    "total_amount"
                ),
            )
            .group_by(Payment.status)
            .order_by(Payment.status)
        )

        results = db.execute(statement).all()

        return [
            {
                "status": status,
                "payment_count": payment_count,
                "total_amount": total_amount,
            }
            for (
                status,
                payment_count,
                total_amount,
            ) in results
        ]