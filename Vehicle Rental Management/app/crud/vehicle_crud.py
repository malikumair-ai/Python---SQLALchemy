from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleUpdate

def create_vehicle(
    db: Session,
    vehicle_data: VehicleCreate,
) -> Vehicle:

    vehicle = Vehicle(
        name=vehicle_data.name,
        model=vehicle_data.model,
        features=vehicle_data.features,
        availability=vehicle_data.availability,
        rental_rate=vehicle_data.rental_rate,
    )

    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)

    return vehicle

def get_vehicle(
    db: Session,
    vehicle_id: int,
) -> Vehicle | None:

    return db.get(Vehicle, vehicle_id)

def get_all_vehicles(
    db: Session,
) -> list[Vehicle]:

    statement = select(Vehicle).order_by(Vehicle.vehicle_id)

    return list(db.scalars(statement).all())

def get_available_vehicles(
    db: Session,
) -> list[Vehicle]:

    statement = (
        select(Vehicle)
        .where(Vehicle.availability.is_(True))
        .order_by(Vehicle.vehicle_id)
    )

    return list(db.scalars(statement).all())

def update_vehicle(
    db: Session,
    vehicle: Vehicle,
    vehicle_data: VehicleUpdate,
) -> Vehicle:

    update_data = vehicle_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(vehicle, field, value)

    db.commit()
    db.refresh(vehicle)
    return vehicle

def delete_vehicle(
    db: Session,
    vehicle: Vehicle,
) -> None:

    db.delete(vehicle)
    db.commit()