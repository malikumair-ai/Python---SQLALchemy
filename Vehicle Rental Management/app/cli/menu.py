from sqlalchemy.orm import Session

from app.cli.customer_cli import (
    create_customer_cli,
    delete_customer_cli,
    get_customer_cli,
    list_customers_cli,
    update_customer_cli,
)

from app.cli.vehicle_cli import (
    create_vehicle_cli,
    delete_vehicle_cli,
    get_vehicle_cli,
    list_available_vehicles_cli,
    list_vehicles_cli,
    update_vehicle_cli,
)

from app.cli.rental_cli import (
    activate_rental_cli,
    cancel_rental_cli,
    complete_rental_cli,
    confirm_rental_cli,
    create_rental_cli,
    delete_rental_cli,
    get_rental_cli,
    list_customer_rentals_cli,
    list_rentals_cli,
    list_vehicle_rentals_cli,
    update_rental_cli,
)

from app.cli.payment_cli import (
    create_payment_cli,
    delete_payment_cli,
    get_payment_cli,
    list_payments_cli,
    list_rental_payments_cli,
    mark_payment_paid_cli,
    refund_payment_cli,
    update_payment_cli,
)

from app.cli.maintenance_cli import (
    cancel_maintenance_cli,
    complete_maintenance_cli,
    create_maintenance_cli,
    delete_maintenance_cli,
    get_maintenance_cli,
    list_maintenance_cli,
    list_vehicle_maintenance_cli,
    update_maintenance_cli,
)


def customer_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 45)
        print("             CUSTOMER MANAGEMENT")
        print("=" * 45)

        print("1. Create Customer")
        print("2. View All Customers")
        print("3. View Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_customer_cli(db)

        elif choice == "2":
            list_customers_cli(db)

        elif choice == "3":
            get_customer_cli(db)

        elif choice == "4":
            update_customer_cli(db)

        elif choice == "5":
            delete_customer_cli(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


def vehicle_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 45)
        print("             VEHICLE MANAGEMENT")
        print("=" * 45)

        print("1. Create Vehicle")
        print("2. View All Vehicles")
        print("3. View Vehicle")
        print("4. View Available Vehicles")
        print("5. Update Vehicle")
        print("6. Delete Vehicle")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_vehicle_cli(db)

        elif choice == "2":
            list_vehicles_cli(db)

        elif choice == "3":
            get_vehicle_cli(db)

        elif choice == "4":
            list_available_vehicles_cli(db)

        elif choice == "5":
            update_vehicle_cli(db)

        elif choice == "6":
            delete_vehicle_cli(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


def rental_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 45)
        print("              RENTAL MANAGEMENT")
        print("=" * 45)

        print("1. Create Rental")
        print("2. View All Rentals")
        print("3. View Rental")
        print("4. View Customer Rentals")
        print("5. View Vehicle Rentals")
        print("6. Update Rental")
        print("7. Confirm Rental")
        print("8. Activate Rental")
        print("9. Complete Rental")
        print("10. Cancel Rental")
        print("11. Delete Rental")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_rental_cli(db)

        elif choice == "2":
            list_rentals_cli(db)

        elif choice == "3":
            get_rental_cli(db)

        elif choice == "4":
            list_customer_rentals_cli(db)

        elif choice == "5":
            list_vehicle_rentals_cli(db)

        elif choice == "6":
            update_rental_cli(db)

        elif choice == "7":
            confirm_rental_cli(db)

        elif choice == "8":
            activate_rental_cli(db)

        elif choice == "9":
            complete_rental_cli(db)

        elif choice == "10":
            cancel_rental_cli(db)

        elif choice == "11":
            delete_rental_cli(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


def payment_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 45)
        print("              PAYMENT MANAGEMENT")
        print("=" * 45)

        print("1. Create Payment")
        print("2. View All Payments")
        print("3. View Payment")
        print("4. View Rental Payments")
        print("5. Mark Payment as Paid")
        print("6. Refund Payment")
        print("7. Update Payment")
        print("8. Delete Payment")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_payment_cli(db)

        elif choice == "2":
            list_payments_cli(db)

        elif choice == "3":
            get_payment_cli(db)

        elif choice == "4":
            list_rental_payments_cli(db)

        elif choice == "5":
            mark_payment_paid_cli(db)

        elif choice == "6":
            refund_payment_cli(db)

        elif choice == "7":
            update_payment_cli(db)

        elif choice == "8":
            delete_payment_cli(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


def maintenance_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 45)
        print("           MAINTENANCE MANAGEMENT")
        print("=" * 45)

        print("1. Schedule Maintenance")
        print("2. View All Maintenance")
        print("3. View Maintenance")
        print("4. View Vehicle Maintenance")
        print("5. Update Maintenance")
        print("6. Complete Maintenance")
        print("7. Cancel Maintenance")
        print("8. Delete Maintenance")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_maintenance_cli(db)

        elif choice == "2":
            list_maintenance_cli(db)

        elif choice == "3":
            get_maintenance_cli(db)

        elif choice == "4":
            list_vehicle_maintenance_cli(db)

        elif choice == "5":
            update_maintenance_cli(db)

        elif choice == "6":
            complete_maintenance_cli(db)

        elif choice == "7":
            cancel_maintenance_cli(db)

        elif choice == "8":
            delete_maintenance_cli(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


def main_menu(db: Session) -> None:

    while True:

        print("\n")
        print("=" * 55)
        print("       VEHICLE RENTAL MANAGEMENT SYSTEM")
        print("=" * 55)

        print("1. Customer Management")
        print("2. Vehicle Management")
        print("3. Rental Management")
        print("4. Payment Management")
        print("5. Maintenance Management")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            customer_menu(db)

        elif choice == "2":
            vehicle_menu(db)

        elif choice == "3":
            rental_menu(db)

        elif choice == "4":
            payment_menu(db)

        elif choice == "5":
            maintenance_menu(db)

        elif choice == "0":
            print("\nThank you for using the system.")
            break

        else:
            print("\nInvalid choice. Please try again.")