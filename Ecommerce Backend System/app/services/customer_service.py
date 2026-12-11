from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.customer import Customer
from app.models.order import Order
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerService:

    @staticmethod
    def create_customer(
        db: Session,
        customer_data: CustomerCreate
    ) -> Customer:

        existing_customer = db.scalar(
            select(Customer).where(
                Customer.email == customer_data.email
            )
        )

        if existing_customer:
            raise ValueError(
                "A customer with this email already exists."
            )

        customer = Customer(
            name=customer_data.name,
            email=customer_data.email,
            phone=customer_data.phone,
            address=customer_data.address,
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)

        return customer

    @staticmethod
    def get_customer(
        db: Session,
        customer_id: int
    ) -> Customer | None:

        statement = select(Customer).where(
            Customer.id == customer_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_customers(
        db: Session
    ) -> list[Customer]:

        statement = select(Customer).order_by(
            Customer.id
        )

        return list(db.scalars(statement).all())

    @staticmethod
    def search_customers(
        db: Session,
        search_term: str
    ) -> list[Customer]:

        statement = (
            select(Customer)
            .where(
                Customer.name.ilike(
                    f"%{search_term}%"
                )
                | Customer.email.ilike(
                    f"%{search_term}%"
                )
            )
            .order_by(Customer.id)
        )

        return list(db.scalars(statement).all())

    @staticmethod
    def update_customer(
        db: Session,
        customer_id: int,
        customer_data: CustomerUpdate
    ) -> Customer | None:

        customer = CustomerService.get_customer(
            db,
            customer_id
        )

        if not customer:
            return None

        update_data = customer_data.model_dump(
            exclude_unset=True
        )

        if "email" in update_data:
            existing_customer = db.scalar(
                select(Customer).where(
                    Customer.email == update_data["email"],
                    Customer.id != customer_id
                )
            )

            if existing_customer:
                raise ValueError(
                    "A customer with this email already exists."
                )

        for field, value in update_data.items():
            setattr(customer, field, value)

        db.commit()
        db.refresh(customer)

        return customer

    @staticmethod
    def delete_customer(
        db: Session,
        customer_id: int
    ) -> bool:

        customer = CustomerService.get_customer(
            db,
            customer_id
        )

        if not customer:
            return False

        existing_order = db.scalar(
            select(Order.id).where(
                Order.customer_id == customer_id
            )
        )

        if existing_order:
            raise ValueError(
                "Customer cannot be deleted because "
                "the customer has existing orders."
            )

        db.delete(customer)
        db.commit()

        return True

    @staticmethod
    def get_customer_order_history(
        db: Session,
        customer_id: int
    ) -> Customer | None:

        statement = (
            select(Customer)
            .options(
                selectinload(Customer.orders)
            )
            .where(Customer.id == customer_id)
        )

        return db.scalar(statement)