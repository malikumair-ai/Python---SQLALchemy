from datetime import datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud import rental_crud, vehicle_crud
from app.models.rental import Rental, RentalStatus
from app.models.maintenance import (
    Maintenance,
    MaintenanceStatus,
)
from app.schemas.rental import RentalCreate, RentalUpdate


class RentalServiceError(Exception):
    pass


def _calculate_rental_amount(
    rental_rate: Decimal,
    start_date: datetime,
    end_date: datetime,
) -> Decimal:

    duration_seconds = (
        end_date - start_date
    ).total_seconds()

    duration_days = max(
        1,
        (duration_seconds / 86400),
    )

    amount = rental_rate * Decimal(str(duration_days))

    return amount.quantize(Decimal("0.01"))


def _check_overlapping_rental(
    db: Session,
    vehicle_id: int,
    start_date: datetime,
    end_date: datetime,
) -> bool:

    statement = select(Rental).where(
        Rental.vehicle_id == vehicle_id,
        Rental.status.in_(
            [
                RentalStatus.PENDING,
                RentalStatus.CONFIRMED,
                RentalStatus.ACTIVE,
            ]
        ),
        Rental.start_date < end_date,
        Rental.end_date > start_date,
    )

    return db.scalars(statement).first() is not None


def _check_vehicle_maintenance(
    db: Session,
    vehicle_id: int,
    start_date: datetime,
    end_date: datetime,
) -> bool:

    statement = select(Maintenance).where(
        Maintenance.vehicle_id == vehicle_id,
        Maintenance.status.in_(
            [
                MaintenanceStatus.SCHEDULED,
                MaintenanceStatus.IN_PROGRESS,
            ]
        ),
        Maintenance.scheduled_date <= end_date,
    )

    maintenance = db.scalars(statement).first()

    if not maintenance:
        return False

    if maintenance.completed_date is None:
        return True

    return maintenance.completed_date >= start_date


def create_rental(
    db: Session,
    rental_data: RentalCreate,
) -> Rental:

    customer = db.get(
        __import__(
            "app.models.customer",
            fromlist=["Customer"],
        ).Customer,
        rental_data.customer_id,
    )

    if not customer:
        raise RentalServiceError(
            f"Customer with ID {rental_data.customer_id} was not found."
        )

    vehicle = vehicle_crud.get_vehicle(
        db,
        rental_data.vehicle_id,
    )

    if not vehicle:
        raise RentalServiceError(
            f"Vehicle with ID {rental_data.vehicle_id} was not found."
        )

    if not vehicle.availability:
        raise RentalServiceError(
            "Vehicle is currently unavailable."
        )

    if rental_data.end_date <= rental_data.start_date:
        raise RentalServiceError(
            "End date must be greater than start date."
        )

    if _check_overlapping_rental(
        db,
        vehicle.vehicle_id,
        rental_data.start_date,
        rental_data.end_date,
    ):
        raise RentalServiceError(
            "Vehicle already has an overlapping rental."
        )

    if _check_vehicle_maintenance(
        db,
        vehicle.vehicle_id,
        rental_data.start_date,
        rental_data.end_date,
    ):
        raise RentalServiceError(
            "Vehicle is scheduled for maintenance during this period."
        )

    calculated_amount = _calculate_rental_amount(
        vehicle.rental_rate,
        rental_data.start_date,
        rental_data.end_date,
    )

    rental_data = rental_data.model_copy(
        update={
            "amount": calculated_amount,
        }
    )

    rental = rental_crud.create_rental(
        db,
        rental_data,
    )

    vehicle.availability = False

    db.commit()
    db.refresh(rental)

    return rental


def get_rental(
    db: Session,
    rental_id: int,
) -> Rental:

    rental = rental_crud.get_rental(
        db,
        rental_id,
    )

    if not rental:
        raise RentalServiceError(
            f"Rental with ID {rental_id} was not found."
        )

    return rental


def get_all_rentals(
    db: Session,
) -> list[Rental]:

    return rental_crud.get_all_rentals(db)


def get_customer_rentals(
    db: Session,
    customer_id: int,
) -> list[Rental]:

    return rental_crud.get_customer_rentals(
        db,
        customer_id,
    )


def get_vehicle_rentals(
    db: Session,
    vehicle_id: int,
) -> list[Rental]:

    return rental_crud.get_vehicle_rentals(
        db,
        vehicle_id,
    )


def update_rental(
    db: Session,
    rental_id: int,
    rental_data: RentalUpdate,
) -> Rental:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status in (
        RentalStatus.COMPLETED,
        RentalStatus.CANCELLED,
    ):
        raise RentalServiceError(
            "Completed or cancelled rentals cannot be updated."
        )

    return rental_crud.update_rental(
        db,
        rental,
        rental_data,
    )


def activate_rental(
    db: Session,
    rental_id: int,
) -> Rental:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status != RentalStatus.CONFIRMED:
        raise RentalServiceError(
            "Only confirmed rentals can be activated."
        )

    rental.status = RentalStatus.ACTIVE

    db.commit()
    db.refresh(rental)

    return rental


def confirm_rental(
    db: Session,
    rental_id: int,
) -> Rental:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status != RentalStatus.PENDING:
        raise RentalServiceError(
            "Only pending rentals can be confirmed."
        )

    rental.status = RentalStatus.CONFIRMED

    db.commit()
    db.refresh(rental)

    return rental


def complete_rental(
    db: Session,
    rental_id: int,
) -> Rental:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status != RentalStatus.ACTIVE:
        raise RentalServiceError(
            "Only active rentals can be completed."
        )

    rental.status = RentalStatus.COMPLETED

    vehicle = vehicle_crud.get_vehicle(
        db,
        rental.vehicle_id,
    )

    if vehicle:
        vehicle.availability = True

    db.commit()
    db.refresh(rental)

    return rental


def cancel_rental(
    db: Session,
    rental_id: int,
) -> Rental:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status in (
        RentalStatus.COMPLETED,
        RentalStatus.CANCELLED,
    ):
        raise RentalServiceError(
            "Rental cannot be cancelled."
        )

    rental.status = RentalStatus.CANCELLED

    vehicle = vehicle_crud.get_vehicle(
        db,
        rental.vehicle_id,
    )

    if vehicle:
        vehicle.availability = True

    db.commit()
    db.refresh(rental)

    return rental


def delete_rental(
    db: Session,
    rental_id: int,
) -> None:

    rental = get_rental(
        db,
        rental_id,
    )

    if rental.status == RentalStatus.ACTIVE:
        raise RentalServiceError(
            "Active rental cannot be deleted."
        )

    rental_crud.delete_rental(
        db,
        rental,
    )