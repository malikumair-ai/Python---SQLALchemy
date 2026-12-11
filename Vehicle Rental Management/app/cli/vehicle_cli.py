from decimal import Decimal, InvalidOperation

from sqlalchemy.orm import Session

from app.schemas.vehicle import VehicleCreate, VehicleUpdate
from app.services.vehicle_service import (
    VehicleServiceError,
    create_vehicle,
    delete_vehicle,
    get_all_vehicles,
    get_available_vehicles,
    get_vehicle,
    update_vehicle,
)


def create_vehicle_cli(db: Session) -> None:
    print("\n========== CREATE VEHICLE ==========")

    name = input("Vehicle Name: ").strip()
    model = input("Vehicle Model: ").strip()
    features = input("Features: ").strip()

    rental_rate_input = input(
        "Rental Rate (per day): "
    ).strip()

    try:
        rental_rate = Decimal(rental_rate_input)

        vehicle_data = VehicleCreate(
            name=name,
            model=model,
            features=features or None,
            availability=True,
            rental_rate=rental_rate,
        )

        vehicle = create_vehicle(
            db,
            vehicle_data,
        )

        print("\nVehicle created successfully!")
        print(f"Vehicle ID: {vehicle.vehicle_id}")

    except InvalidOperation:
        print("\nPlease enter a valid rental rate.")

    except VehicleServiceError as error:
        print(f"\nVehicle Error: {error}")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def list_vehicles_cli(db: Session) -> None:
    print("\n========== ALL VEHICLES ==========")

    vehicles = get_all_vehicles(db)

    if not vehicles:
        print("No vehicles found.")
        return

    for vehicle in vehicles:
        print(
            f"\nID: {vehicle.vehicle_id}"
            f"\nName: {vehicle.name}"
            f"\nModel: {vehicle.model}"
            f"\nFeatures: {vehicle.features or 'N/A'}"
            f"\nRental Rate: {vehicle.rental_rate}"
            f"\nAvailable: "
            f"{'Yes' if vehicle.availability else 'No'}"
        )

        print("-" * 40)


def get_vehicle_cli(db: Session) -> None:
    print("\n========== GET VEHICLE ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        vehicle = get_vehicle(
            db,
            vehicle_id,
        )

        print("\nVehicle Found!")
        print(f"ID: {vehicle.vehicle_id}")
        print(f"Name: {vehicle.name}")
        print(f"Model: {vehicle.model}")
        print(f"Features: {vehicle.features or 'N/A'}")
        print(f"Rental Rate: {vehicle.rental_rate}")
        print(
            f"Available: "
            f"{'Yes' if vehicle.availability else 'No'}"
        )

    except VehicleServiceError as error:
        print(f"\nVehicle Error: {error}")

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")


def list_available_vehicles_cli(
    db: Session,
) -> None:

    print("\n========== AVAILABLE VEHICLES ==========")

    vehicles = get_available_vehicles(db)

    if not vehicles:
        print("No vehicles are currently available.")
        return

    for vehicle in vehicles:
        print(
            f"\nID: {vehicle.vehicle_id}"
            f"\nName: {vehicle.name}"
            f"\nModel: {vehicle.model}"
            f"\nFeatures: {vehicle.features or 'N/A'}"
            f"\nRental Rate: {vehicle.rental_rate}"
        )

        print("-" * 40)


def update_vehicle_cli(db: Session) -> None:
    print("\n========== UPDATE VEHICLE ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        vehicle = get_vehicle(
            db,
            vehicle_id,
        )

        print("\nPress ENTER to keep existing value.")

        name = input(
            f"Name [{vehicle.name}]: "
        ).strip()

        model = input(
            f"Model [{vehicle.model}]: "
        ).strip()

        features = input(
            f"Features [{vehicle.features or 'N/A'}]: "
        ).strip()

        rental_rate_input = input(
            f"Rental Rate [{vehicle.rental_rate}]: "
        ).strip()

        availability_input = input(
            f"Available "
            f"[{'yes' if vehicle.availability else 'no'}] "
            "(yes/no): "
        ).strip().lower()

        rental_rate = None

        if rental_rate_input:
            rental_rate = Decimal(
                rental_rate_input
            )

        availability = None

        if availability_input == "yes":
            availability = True

        elif availability_input == "no":
            availability = False

        vehicle_data = VehicleUpdate(
            name=name or None,
            model=model or None,
            features=features or None,
            rental_rate=rental_rate,
            availability=availability,
        )

        updated_vehicle = update_vehicle(
            db,
            vehicle_id,
            vehicle_data,
        )

        print("\nVehicle updated successfully!")

        print(
            f"ID: {updated_vehicle.vehicle_id}"
            f"\nName: {updated_vehicle.name}"
            f"\nModel: {updated_vehicle.model}"
            f"\nFeatures: {updated_vehicle.features or 'N/A'}"
            f"\nRental Rate: {updated_vehicle.rental_rate}"
            f"\nAvailable: "
            f"{'Yes' if updated_vehicle.availability else 'No'}"
        )

    except InvalidOperation:
        print("\nPlease enter a valid rental rate.")

    except VehicleServiceError as error:
        print(f"\nVehicle Error: {error}")

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")


def delete_vehicle_cli(db: Session) -> None:
    print("\n========== DELETE VEHICLE ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        vehicle = get_vehicle(
            db,
            vehicle_id,
        )

        print(
            f"\nVehicle: {vehicle.name}"
            f"\nModel: {vehicle.model}"
        )

        confirmation = input(
            "Are you sure you want to delete this vehicle? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Deletion cancelled.")
            return

        delete_vehicle(
            db,
            vehicle_id,
        )

        print("Vehicle deleted successfully.")

    except VehicleServiceError as error:
        print(f"\nVehicle Error: {error}")

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")