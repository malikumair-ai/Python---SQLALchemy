from datetime import datetime
from decimal import Decimal, InvalidOperation

from sqlalchemy.orm import Session

from app.models.maintenance import MaintenanceStatus
from app.schemas.maintenance import (
    MaintenanceCreate,
    MaintenanceUpdate,
)
from app.services.maintenance_service import (
    MaintenanceServiceError,
    cancel_maintenance,
    complete_maintenance,
    create_maintenance,
    delete_maintenance,
    get_all_maintenance,
    get_maintenance,
    get_vehicle_maintenance,
    update_maintenance,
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


def create_maintenance_cli(db: Session) -> None:
    print("\n========== CREATE MAINTENANCE ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        maintenance_type = input(
            "Maintenance Type: "
        ).strip()

        description = input(
            "Description: "
        ).strip()

        scheduled_date = get_datetime_input(
            "Scheduled Date"
        )

        cost_input = input(
            "Maintenance Cost: "
        ).strip()

        cost = Decimal(cost_input)

        maintenance_data = MaintenanceCreate(
            vehicle_id=vehicle_id,
            maintenance_type=maintenance_type,
            description=description or None,
            scheduled_date=scheduled_date,
            completed_date=None,
            status=MaintenanceStatus.SCHEDULED,
            cost=cost,
        )

        maintenance = create_maintenance(
            db,
            maintenance_data,
        )

        print("\nMaintenance scheduled successfully!")

        print(
            f"Maintenance ID: {maintenance.maintenance_id}"
            f"\nVehicle ID: {maintenance.vehicle_id}"
            f"\nType: {maintenance.maintenance_type}"
            f"\nDescription: "
            f"{maintenance.description or 'N/A'}"
            f"\nScheduled: {maintenance.scheduled_date}"
            f"\nStatus: {maintenance.status.value}"
            f"\nCost: {maintenance.cost}"
        )

    except InvalidOperation:
        print("\nPlease enter a valid maintenance cost.")

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def list_maintenance_cli(db: Session) -> None:
    print("\n========== ALL MAINTENANCE ==========")

    maintenance_records = get_all_maintenance(db)

    if not maintenance_records:
        print("No maintenance records found.")
        return

    for maintenance in maintenance_records:
        print(
            f"\nMaintenance ID: "
            f"{maintenance.maintenance_id}"
            f"\nVehicle ID: {maintenance.vehicle_id}"
            f"\nType: {maintenance.maintenance_type}"
            f"\nDescription: "
            f"{maintenance.description or 'N/A'}"
            f"\nScheduled: "
            f"{maintenance.scheduled_date}"
            f"\nCompleted: "
            f"{maintenance.completed_date or 'N/A'}"
            f"\nStatus: {maintenance.status.value}"
            f"\nCost: {maintenance.cost}"
        )

        print("-" * 45)


def get_maintenance_cli(db: Session) -> None:
    print("\n========== GET MAINTENANCE ==========")

    try:
        maintenance_id = int(
            input("Maintenance ID: ")
        )

        maintenance = get_maintenance(
            db,
            maintenance_id,
        )

        print("\nMaintenance Found!")

        print(
            f"Maintenance ID: "
            f"{maintenance.maintenance_id}"
            f"\nVehicle ID: {maintenance.vehicle_id}"
            f"\nType: {maintenance.maintenance_type}"
            f"\nDescription: "
            f"{maintenance.description or 'N/A'}"
            f"\nScheduled: "
            f"{maintenance.scheduled_date}"
            f"\nCompleted: "
            f"{maintenance.completed_date or 'N/A'}"
            f"\nStatus: {maintenance.status.value}"
            f"\nCost: {maintenance.cost}"
        )

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print(
            "\nPlease enter a valid maintenance ID."
        )


def list_vehicle_maintenance_cli(
    db: Session,
) -> None:

    print("\n========== VEHICLE MAINTENANCE ==========")

    try:
        vehicle_id = int(
            input("Vehicle ID: ")
        )

        records = get_vehicle_maintenance(
            db,
            vehicle_id,
        )

        if not records:
            print(
                "No maintenance records found "
                "for this vehicle."
            )
            return

        for maintenance in records:
            print(
                f"\nMaintenance ID: "
                f"{maintenance.maintenance_id}"
                f"\nType: {maintenance.maintenance_type}"
                f"\nScheduled: "
                f"{maintenance.scheduled_date}"
                f"\nCompleted: "
                f"{maintenance.completed_date or 'N/A'}"
                f"\nStatus: {maintenance.status.value}"
                f"\nCost: {maintenance.cost}"
            )

            print("-" * 40)

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print("\nPlease enter a valid vehicle ID.")


def complete_maintenance_cli(db: Session) -> None:
    print("\n========== COMPLETE MAINTENANCE ==========")

    try:
        maintenance_id = int(
            input("Maintenance ID: ")
        )

        maintenance = complete_maintenance(
            db,
            maintenance_id,
        )

        print(
            f"\nMaintenance "
            f"{maintenance.maintenance_id} "
            "completed successfully."
        )

        print(
            f"Completed Date: "
            f"{maintenance.completed_date}"
        )

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print(
            "\nPlease enter a valid maintenance ID."
        )


def cancel_maintenance_cli(db: Session) -> None:
    print("\n========== CANCEL MAINTENANCE ==========")

    try:
        maintenance_id = int(
            input("Maintenance ID: ")
        )

        maintenance = get_maintenance(
            db,
            maintenance_id,
        )

        print(
            f"\nMaintenance ID: "
            f"{maintenance.maintenance_id}"
            f"\nType: {maintenance.maintenance_type}"
            f"\nStatus: {maintenance.status.value}"
        )

        confirmation = input(
            "Are you sure you want to cancel "
            "this maintenance? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Cancellation aborted.")
            return

        maintenance = cancel_maintenance(
            db,
            maintenance_id,
        )

        print(
            f"\nMaintenance "
            f"{maintenance.maintenance_id} "
            "cancelled successfully."
        )

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print(
            "\nPlease enter a valid maintenance ID."
        )


def update_maintenance_cli(db: Session) -> None:
    print("\n========== UPDATE MAINTENANCE ==========")

    try:
        maintenance_id = int(
            input("Maintenance ID: ")
        )

        maintenance = get_maintenance(
            db,
            maintenance_id,
        )

        print(
            "\nPress ENTER to keep "
            "the existing value."
        )

        maintenance_type = input(
            f"Type [{maintenance.maintenance_type}]: "
        ).strip()

        description = input(
            f"Description "
            f"[{maintenance.description or 'N/A'}]: "
        ).strip()

        scheduled_input = input(
            f"Scheduled "
            f"[{maintenance.scheduled_date}]: "
        ).strip()

        cost_input = input(
            f"Cost [{maintenance.cost}]: "
        ).strip()

        scheduled_date = None
        cost = None

        if scheduled_input:
            scheduled_date = datetime.strptime(
                scheduled_input,
                DATE_FORMAT,
            )

        if cost_input:
            cost = Decimal(cost_input)

        maintenance_data = MaintenanceUpdate(
            maintenance_type=(
                maintenance_type
                or None
            ),
            description=(
                description
                or None
            ),
            scheduled_date=scheduled_date,
            cost=cost,
        )

        updated = update_maintenance(
            db,
            maintenance_id,
            maintenance_data,
        )

        print(
            "\nMaintenance updated successfully!"
        )

        print(
            f"Maintenance ID: "
            f"{updated.maintenance_id}"
            f"\nType: {updated.maintenance_type}"
            f"\nDescription: "
            f"{updated.description or 'N/A'}"
            f"\nScheduled: "
            f"{updated.scheduled_date}"
            f"\nStatus: {updated.status.value}"
            f"\nCost: {updated.cost}"
        )

    except InvalidOperation:
        print(
            "\nPlease enter a valid maintenance cost."
        )

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print(
            "\nInvalid input. "
            "Check the ID or date format."
        )


def delete_maintenance_cli(db: Session) -> None:
    print("\n========== DELETE MAINTENANCE ==========")

    try:
        maintenance_id = int(
            input("Maintenance ID: ")
        )

        maintenance = get_maintenance(
            db,
            maintenance_id,
        )

        print(
            f"\nMaintenance ID: "
            f"{maintenance.maintenance_id}"
            f"\nType: {maintenance.maintenance_type}"
            f"\nStatus: {maintenance.status.value}"
        )

        confirmation = input(
            "Are you sure you want to delete "
            "this maintenance? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("Deletion cancelled.")
            return

        delete_maintenance(
            db,
            maintenance_id,
        )

        print(
            "Maintenance deleted successfully."
        )

    except MaintenanceServiceError as error:
        print(f"\nMaintenance Error: {error}")

    except ValueError:
        print(
            "\nPlease enter a valid maintenance ID."
        )