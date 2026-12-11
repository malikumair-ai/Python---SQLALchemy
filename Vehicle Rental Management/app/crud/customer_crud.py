from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate

def create_customer(
    db: Session,
    customer_data: CustomerCreate,
) -> Customer:

    customer = Customer(
        name=customer_data.name,
        email=customer_data.email,
        phone=customer_data.phone,
        address=customer_data.address,
        license=customer_data.license,
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

def get_customer(
    db: Session,
    customer_id: int,
) -> Customer | None:

    return db.get(Customer, customer_id)

def get_all_customers(
    db: Session,
) -> list[Customer]:

    statement = select(Customer).order_by(Customer.customer_id)

    return list(db.scalars(statement).all())

def get_customer_by_email(
    db: Session,
    email: str,
) -> Customer | None:

    statement = select(Customer).where(Customer.email == email)

    return db.scalars(statement).first()

def get_customer_by_phone(
    db: Session,
    phone: str,
) -> Customer | None:

    statement = select(Customer).where(Customer.phone == phone)

    return db.scalars(statement).first()

def get_customer_by_license(
    db: Session,
    license_number: str,
) -> Customer | None:

    statement = select(Customer).where(
        Customer.license == license_number
    )

    return db.scalars(statement).first()

def update_customer(
    db: Session,
    customer: Customer,
    customer_data: CustomerUpdate,
) -> Customer:

    update_data = customer_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(customer, field, value)

    db.commit()
    db.refresh(customer)
    return customer

def delete_customer(
    db: Session,
    customer: Customer,
) -> None:

    db.delete(customer)
    db.commit()