from sqlalchemy.orm import Session

from app.schemas.customer import CustomerCreate, CustomerUpdate
from app.services.customer_service import (
    CustomerServiceError,
    create_customer,
    delete_customer,
    get_all_customers,
    get_customer,
    update_customer,
)


def create_customer_cli(db: Session) -> None:
    print("\n========== CREATE CUSTOMER ==========")

    name = input("Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    address = input("Address: ").strip()
    license_number = input("License: ").strip()

    try:
        customer_data = CustomerCreate(
            name=name,
            email=email,
            phone=phone,
            address=address,
            license=license_number,
        )

        customer = create_customer(
            db,
            customer_data,
        )

        print("\nCustomer created successfully!")
        print(f"Customer ID: {customer.customer_id}")

    except CustomerServiceError as error:
        print(f"\nCustomer Error: {error}")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def list_customers_cli(db: Session) -> None:
    print("\n========== ALL CUSTOMERS ==========")

    customers = get_all_customers(db)

    if not customers:
        print("No customers found.")
        return

    for customer in customers:
        print(
            f"\nID: {customer.customer_id}"
            f"\nName: {customer.name}"
            f"\nEmail: {customer.email}"
            f"\nPhone: {customer.phone}"
            f"\nAddress: {customer.address}"
            f"\nLicense: {customer.license}"
        )
        print("-" * 40)


def get_customer_cli(db: Session) -> None:
    print("\n========== GET CUSTOMER ==========")

    try:
        customer_id = int(
            input("Customer ID: ")
        )

        customer = get_customer(
            db,
            customer_id,
        )

        print("\nCustomer Found!")
        print(f"ID: {customer.customer_id}")
        print(f"Name: {customer.name}")
        print(f"Email: {customer.email}")
        print(f"Phone: {customer.phone}")
        print(f"Address: {customer.address}")
        print(f"License: {customer.license}")

    except CustomerServiceError as error:
        print(f"\nCustomer Error: {error}")

    except ValueError:
        print("\nPlease enter a valid customer ID.")


def update_customer_cli(db: Session) -> None:
    print("\n========== UPDATE CUSTOMER ==========")

    try:
        customer_id = int(
            input("Customer ID: ")
        )

        customer = get_customer(
            db,
            customer_id,
        )

        print("\nPress ENTER to keep the existing value.")

        name = input(
            f"Name [{customer.name}]: "
        ).strip()

        email = input(
            f"Email [{customer.email}]: "
        ).strip()

        phone = input(
            f"Phone [{customer.phone}]: "
        ).strip()

        address = input(
            f"Address [{customer.address}]: "
        ).strip()

        license_number = input(
            f"License [{customer.license}]: "
        ).strip()

        update_data = CustomerUpdate(
            name=name or None,
            email=email or None,
            phone=phone or None,
            address=address or None,
            license=license_number or None,
        )

        updated_customer = update_customer(
            db,
            customer_id,
            update_data,
        )

        print("\nCustomer updated successfully!")
        print(f"ID: {updated_customer.customer_id}")
        print(f"Name: {updated_customer.name}")
        print(f"Email: {updated_customer.email}")
        print(f"Phone: {updated_customer.phone}")
        print(f"Address: {updated_customer.address}")
        print(f"License: {updated_customer.license}")

    except CustomerServiceError as error:
        print(f"\nCustomer Error: {error}")

    except ValueError:
        print("\nPlease enter a valid customer ID.")


def delete_customer_cli(db: Session) -> None:
    print("\n========== DELETE CUSTOMER ==========")

    try:
        customer_id = int(
            input("Customer ID: ")
        )

        customer = get_customer(
            db,
            customer_id,
        )

        print(
            f"\nCustomer: {customer.name}"
            f"\nEmail: {customer.email}"
        )

        confirmation = input(
            "Are you sure you want to delete this customer? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Deletion cancelled.")
            return

        delete_customer(
            db,
            customer_id,
        )

        print("Customer deleted successfully.")

    except CustomerServiceError as error:
        print(f"\nCustomer Error: {error}")

    except ValueError:
        print("\nPlease enter a valid customer ID.")