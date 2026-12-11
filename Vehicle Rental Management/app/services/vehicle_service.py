from decimal import Decimal

from sqlalchemy.orm import Session

from app.crud import vehicle_crud
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleUpdate


class VehicleServiceError(Exception):
    pass


def create_vehicle(
    db: Session,
    vehicle_data: VehicleCreate,
) -> Vehicle:

    if vehicle_data.rental_rate <= Decimal("0"):
        raise VehicleServiceError(
            "Rental rate must be greater than zero."
        )

    return vehicle_crud.create_vehicle(
        db,
        vehicle_data,
    )


def get_vehicle(
    db: Session,
    vehicle_id: int,
) -> Vehicle:

    vehicle = vehicle_crud.get_vehicle(
        db,
        vehicle_id,
    )

    if not vehicle:
        raise VehicleServiceError(
            f"Vehicle with ID {vehicle_id} was not found."
        )

    return vehicle


def get_all_vehicles(
    db: Session,
) -> list[Vehicle]:

    return vehicle_crud.get_all_vehicles(db)


def get_available_vehicles(
    db: Session,
) -> list[Vehicle]:

    return vehicle_crud.get_available_vehicles(db)


def update_vehicle(
    db: Session,
    vehicle_id: int,
    vehicle_data: VehicleUpdate,
) -> Vehicle:

    vehicle = get_vehicle(
        db,
        vehicle_id,
    )

    if (
        vehicle_data.rental_rate is not None
        and vehicle_data.rental_rate <= Decimal("0")
    ):
        raise VehicleServiceError(
            "Rental rate must be greater than zero."
        )

    return vehicle_crud.update_vehicle(
        db,
        vehicle,
        vehicle_data,
    )


def delete_vehicle(
    db: Session,
    vehicle_id: int,
) -> None:

    vehicle = get_vehicle(
        db,
        vehicle_id,
    )

    if vehicle.rentals:
        raise VehicleServiceError(
            "Vehicle cannot be deleted because rental records exist."
        )

    if vehicle.maintenance_records:
        raise VehicleServiceError(
            "Vehicle cannot be deleted because maintenance records exist."
        )

    vehicle_crud.delete_vehicle(
        db,
        vehicle,
    )