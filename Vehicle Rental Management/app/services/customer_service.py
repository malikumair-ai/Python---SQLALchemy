from sqlalchemy.orm import Session

from app.crud import customer_crud
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


class CustomerServiceError(Exception):
    pass


def create_customer(
    db: Session,
    customer_data: CustomerCreate,
) -> Customer:

    if customer_crud.get_customer_by_email(
        db,
        customer_data.email,
    ):
        raise CustomerServiceError(
            "A customer with this email already exists."
        )

    if customer_crud.get_customer_by_phone(
        db,
        customer_data.phone,
    ):
        raise CustomerServiceError(
            "A customer with this phone number already exists."
        )

    if customer_crud.get_customer_by_license(
        db,
        customer_data.license,
    ):
        raise CustomerServiceError(
            "A customer with this license already exists."
        )

    return customer_crud.create_customer(
        db,
        customer_data,
    )


def get_customer(
    db: Session,
    customer_id: int,
) -> Customer:

    customer = customer_crud.get_customer(
        db,
        customer_id,
    )

    if not customer:
        raise CustomerServiceError(
            f"Customer with ID {customer_id} was not found."
        )

    return customer


def get_all_customers(
    db: Session,
) -> list[Customer]:

    return customer_crud.get_all_customers(db)


def update_customer(
    db: Session,
    customer_id: int,
    customer_data: CustomerUpdate,
) -> Customer:

    customer = get_customer(db, customer_id)

    update_data = customer_data.model_dump(
        exclude_unset=True
    )

    if "email" in update_data:
        existing = customer_crud.get_customer_by_email(
            db,
            update_data["email"],
        )

        if existing and existing.customer_id != customer_id:
            raise CustomerServiceError(
                "Another customer already uses this email."
            )

    if "phone" in update_data:
        existing = customer_crud.get_customer_by_phone(
            db,
            update_data["phone"],
        )

        if existing and existing.customer_id != customer_id:
            raise CustomerServiceError(
                "Another customer already uses this phone number."
            )

    if "license" in update_data:
        existing = customer_crud.get_customer_by_license(
            db,
            update_data["license"],
        )

        if existing and existing.customer_id != customer_id:
            raise CustomerServiceError(
                "Another customer already uses this license."
            )

    return customer_crud.update_customer(
        db,
        customer,
        customer_data,
    )


def delete_customer(
    db: Session,
    customer_id: int,
) -> None:

    customer = get_customer(db, customer_id)

    customer_crud.delete_customer(
        db,
        customer,
    )