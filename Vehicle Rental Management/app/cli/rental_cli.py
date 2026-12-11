from datetime import datetime

from sqlalchemy.orm import Session

from app.models.rental import RentalStatus
from app.schemas.rental import RentalCreate, RentalUpdate
from app.services.rental_service import (
    RentalServiceError,
    activate_rental,
    cancel_rental,
    complete_rental,
    confirm_rental,
    create_rental,
    delete_rental,
    get_all_rentals,
    get_customer_rentals,
    get_rental,
    get_vehicle_rentals,
)


DATE_FORMAT = "%Y-%m-%d %H:%M"


def get_datetime_input(prompt: str) -> datetime:
    while True:
        value = input(
            f"{prompt} ({DATE_FORMAT}): "
        ).strip()

        try:
            return datetime.strptime(
                value,
                DATE_FORMAT,
            )

        except ValueError:
            print(
                f"Invalid date/time. "
                f"Use format: {DATE_FORMAT}"
            )


def create_rental_cli(db: Session) -> None:
    print("\n========== CREATE RENTAL ==========")

    try:
        customer_id = int(
            input("Customer ID: ")
        )

        vehicle_id = int(
            input("Vehicle ID: ")
        )

        start_date = get_datetime_input(
            "Start Date"
        )

        end_date = get_datetime_input(
            "End Date"
        )

        pickup_location = input(
            "Pickup Location: "
        ).strip()

        drop_location = input(
            "Drop Location: "
        ).strip()

        # Amount will be calculated by the service.
        rental_data = RentalCreate(
            customer_id=customer_id,
            vehicle_id=vehicle_id,
            start_date=start_date,
            end_date=end_date,
            pickup_location=pickup_location,
            drop_location=drop_location,
            amount=1,
            status=RentalStatus.PENDING,
        )

        rental = create_rental(
            db,
            rental_data,
        )

        print("\nRental created successfully!")
        print(f"Rental ID: {rental.rental_id}")
        print(f"Customer ID: {rental.customer_id}")
        print(f"Vehicle ID: {rental.vehicle_id}")
        print(f"Start: {rental.start_date}")
        print(f"End: {rental.end_date}")
        print(f"Amount: {rental.amount}")
        print(f"Status: {rental.status.value}")

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter valid numeric IDs.")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def list_rentals_cli(db: Session) -> None:
    print("\n========== ALL RENTALS ==========")

    rentals = get_all_rentals(db)

    if not rentals:
        print("No rentals found.")
        return

    for rental in rentals:
        print(
            f"\nRental ID: {rental.rental_id}"
            f"\nCustomer ID: {rental.customer_id}"
            f"\nVehicle ID: {rental.vehicle_id}"
            f"\nStart: {rental.start_date}"
            f"\nEnd: {rental.end_date}"
            f"\nPickup: {rental.pickup_location}"
            f"\nDrop: {rental.drop_location}"
            f"\nAmount: {rental.amount}"
            f"\nStatus: {rental.status.value}"
        )

        print("-" * 45)


def get_rental_cli(db: Session) -> None:
    print("\n========== GET RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = get_rental(
            db,
            rental_id,
        )

        print("\nRental Found!")

        print(
            f"Rental ID: {rental.rental_id}"
            f"\nCustomer ID: {rental.customer_id}"
            f"\nVehicle ID: {rental.vehicle_id}"
            f"\nStart: {rental.start_date}"
            f"\nEnd: {rental.end_date}"
            f"\nPickup: {rental.pickup_location}"
            f"\nDrop: {rental.drop_location}"
            f"\nAmount: {rental.amount}"
            f"\nStatus: {rental.status.value}"
        )

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def list_customer_rentals_cli(
    db: Session,
) -> None:

    print("\n========== CUSTOMER RENTALS ==========")

    try:
        customer_id = int(
            input("Customer ID: ")
        )

        rentals = get_customer_rentals(
            db,
            customer_id,
        )

        if not rentals:
            print("No rentals found for this customer.")
            return

        for rental in rentals:
            print(
                f"\nRental ID: {rental.rental_id}"
                f"\nVehicle ID: {rental.vehicle_id}"
                f"\nStart: {rental.start_date}"
                f"\nEnd: {rental.end_date}"
                f"\nAmount: {rental.amount}"
                f"\nStatus: {rental.status.value}"
            )

            print("-" * 40)

    except ValueError:
        print("\nPlease enter a valid customer ID.")


def list_vehicle_rentals_cli(
    db: Session,
) -> None:

    print("\n========== VEHICLE RENTALS ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        rentals = get_vehicle_rentals(
            db,
            vehicle_id,
        )

        if not rentals:
            print("No rentals found for this vehicle.")
            return

        for rental in rentals:
            print(
                f"\nRental ID: {rental.rental_id}"
                f"\nCustomer ID: {rental.customer_id}"
                f"\nStart: {rental.start_date}"
                f"\nEnd: {rental.end_date}"
                f"\nAmount: {rental.amount}"
                f"\nStatus: {rental.status.value}"
            )

            print("-" * 40)

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")


def confirm_rental_cli(db: Session) -> None:
    print("\n========== CONFIRM RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = confirm_rental(
            db,
            rental_id,
        )

        print(
            f"Rental {rental.rental_id} "
            "confirmed successfully."
        )

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def activate_rental_cli(db: Session) -> None:
    print("\n========== ACTIVATE RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = activate_rental(
            db,
            rental_id,
        )

        print(
            f"Rental {rental.rental_id} "
            "activated successfully."
        )

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def complete_rental_cli(db: Session) -> None:
    print("\n========== COMPLETE RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = complete_rental(
            db,
            rental_id,
        )

        print(
            f"Rental {rental.rental_id} "
            "completed successfully."
        )

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def cancel_rental_cli(db: Session) -> None:
    print("\n========== CANCEL RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = cancel_rental(
            db,
            rental_id,
        )

        print(
            f"Rental {rental.rental_id} "
            "cancelled successfully."
        )

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")


def update_rental_cli(db: Session) -> None:
    print("\n========== UPDATE RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = get_rental(
            db,
            rental_id,
        )

        print(
            "\nPress ENTER to keep the existing value."
        )

        start_input = input(
            f"Start [{rental.start_date}]: "
        ).strip()

        end_input = input(
            f"End [{rental.end_date}]: "
        ).strip()

        pickup = input(
            f"Pickup [{rental.pickup_location}]: "
        ).strip()

        drop = input(
            f"Drop [{rental.drop_location}]: "
        ).strip()

        start_date = None
        end_date = None

        if start_input:
            start_date = datetime.strptime(
                start_input,
                DATE_FORMAT,
            )

        if end_input:
            end_date = datetime.strptime(
                end_input,
                DATE_FORMAT,
            )

        rental_data = RentalUpdate(
            start_date=start_date,
            end_date=end_date,
            pickup_location=pickup or None,
            drop_location=drop or None,
        )

        from app.services.rental_service import update_rental

        updated_rental = update_rental(
            db,
            rental_id,
            rental_data,
        )

        print("\nRental updated successfully!")
        print(f"Rental ID: {updated_rental.rental_id}")
        print(f"Start: {updated_rental.start_date}")
        print(f"End: {updated_rental.end_date}")
        print(f"Pickup: {updated_rental.pickup_location}")
        print(f"Drop: {updated_rental.drop_location}")

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print(
            "\nInvalid input. "
            "Check the rental ID or date format."
        )


def delete_rental_cli(db: Session) -> None:
    print("\n========== DELETE RENTAL ==========")

    try:
        rental_id = int(
            input("Rental ID: ")
        )

        rental = get_rental(
            db,
            rental_id,
        )

        print(
            f"\nRental ID: {rental.rental_id}"
            f"\nStatus: {rental.status.value}"
        )

        confirmation = input(
            "Are you sure you want to delete this rental? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Deletion cancelled.")
            return

        delete_rental(
            db,
            rental_id,
        )

        print("Rental deleted successfully.")

    except RentalServiceError as error:
        print(f"\nRental Error: {error}")

    except ValueError:
        print("\nPlease enter a valid rental ID.")