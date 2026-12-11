from sqlalchemy.orm import Session

from app.crud import maintenance_crud, vehicle_crud
from app.models.maintenance import (
    Maintenance,
    MaintenanceStatus,
)
from app.schemas.maintenance import (
    MaintenanceCreate,
    MaintenanceUpdate,
)


class MaintenanceServiceError(Exception):
    pass


def create_maintenance(
    db: Session,
    maintenance_data: MaintenanceCreate,
) -> Maintenance:

    vehicle = vehicle_crud.get_vehicle(
        db,
        maintenance_data.vehicle_id,
    )

    if not vehicle:
        raise MaintenanceServiceError(
            f"Vehicle with ID {maintenance_data.vehicle_id} "
            "was not found."
        )

    if maintenance_data.cost < 0:
        raise MaintenanceServiceError(
            "Maintenance cost cannot be negative."
        )

    maintenance = maintenance_crud.create_maintenance(
        db,
        maintenance_data,
    )

    if maintenance_data.status in (
        MaintenanceStatus.SCHEDULED,
        MaintenanceStatus.IN_PROGRESS,
    ):
        vehicle.availability = False
        db.commit()

    return maintenance


def get_maintenance(
    db: Session,
    maintenance_id: int,
) -> Maintenance:

    maintenance = maintenance_crud.get_maintenance(
        db,
        maintenance_id,
    )

    if not maintenance:
        raise MaintenanceServiceError(
            f"Maintenance with ID {maintenance_id} was not found."
        )

    return maintenance


def get_all_maintenance(
    db: Session,
) -> list[Maintenance]:

    return maintenance_crud.get_all_maintenance(db)


def get_vehicle_maintenance(
    db: Session,
    vehicle_id: int,
) -> list[Maintenance]:

    vehicle = vehicle_crud.get_vehicle(
        db,
        vehicle_id,
    )

    if not vehicle:
        raise MaintenanceServiceError(
            f"Vehicle with ID {vehicle_id} was not found."
        )

    return maintenance_crud.get_vehicle_maintenance(
        db,
        vehicle_id,
    )


def update_maintenance(
    db: Session,
    maintenance_id: int,
    maintenance_data: MaintenanceUpdate,
) -> Maintenance:

    maintenance = get_maintenance(
        db,
        maintenance_id,
    )

    if (
        maintenance_data.cost is not None
        and maintenance_data.cost < 0
    ):
        raise MaintenanceServiceError(
            "Maintenance cost cannot be negative."
        )

    return maintenance_crud.update_maintenance(
        db,
        maintenance,
        maintenance_data,
    )


def complete_maintenance(
    db: Session,
    maintenance_id: int,
) -> Maintenance:

    maintenance = get_maintenance(
        db,
        maintenance_id,
    )

    if maintenance.status == MaintenanceStatus.COMPLETED:
        raise MaintenanceServiceError(
            "Maintenance is already completed."
        )

    maintenance.status = MaintenanceStatus.COMPLETED

    if maintenance.completed_date is None:
        from datetime import datetime

        maintenance.completed_date = datetime.utcnow()

    vehicle = vehicle_crud.get_vehicle(
        db,
        maintenance.vehicle_id,
    )

    if vehicle:
        vehicle.availability = True

    db.commit()
    db.refresh(maintenance)

    return maintenance


def cancel_maintenance(
    db: Session,
    maintenance_id: int,
) -> Maintenance:

    maintenance = get_maintenance(
        db,
        maintenance_id,
    )

    if maintenance.status == MaintenanceStatus.COMPLETED:
        raise MaintenanceServiceError(
            "Completed maintenance cannot be cancelled."
        )

    maintenance.status = MaintenanceStatus.CANCELLED

    vehicle = vehicle_crud.get_vehicle(
        db,
        maintenance.vehicle_id,
    )

    if vehicle:
        vehicle.availability = True

    db.commit()
    db.refresh(maintenance)

    return maintenance


def delete_maintenance(
    db: Session,
    maintenance_id: int,
) -> None:

    maintenance = get_maintenance(
        db,
        maintenance_id,
    )

    if maintenance.status == MaintenanceStatus.IN_PROGRESS:
        raise MaintenanceServiceError(
            "In-progress maintenance cannot be deleted."
        )

    maintenance_crud.delete_maintenance(
        db,
        maintenance,
    )