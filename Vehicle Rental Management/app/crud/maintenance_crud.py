from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.maintenance import Maintenance, MaintenanceStatus
from app.schemas.maintenance import MaintenanceCreate, MaintenanceUpdate


def create_maintenance(
    db: Session,
    maintenance_data: MaintenanceCreate,
) -> Maintenance:

    maintenance = Maintenance(
        vehicle_id=maintenance_data.vehicle_id,
        maintenance_type=maintenance_data.maintenance_type,
        description=maintenance_data.description,
        scheduled_date=maintenance_data.scheduled_date,
        completed_date=maintenance_data.completed_date,
        status=maintenance_data.status,
        cost=maintenance_data.cost,
    )

    db.add(maintenance)
    db.commit()
    db.refresh(maintenance)

    return maintenance


def get_maintenance(
    db: Session,
    maintenance_id: int,
) -> Maintenance | None:

    return db.get(Maintenance, maintenance_id)


def get_all_maintenance(
    db: Session,
) -> list[Maintenance]:

    statement = (
        select(Maintenance)
        .order_by(Maintenance.maintenance_id)
    )

    return list(db.scalars(statement).all())


def get_vehicle_maintenance(
    db: Session,
    vehicle_id: int,
) -> list[Maintenance]:

    statement = (
        select(Maintenance)
        .where(Maintenance.vehicle_id == vehicle_id)
        .order_by(Maintenance.scheduled_date.desc())
    )

    return list(db.scalars(statement).all())


def get_scheduled_maintenance(
    db: Session,
) -> list[Maintenance]:

    statement = (
        select(Maintenance)
        .where(
            Maintenance.status == MaintenanceStatus.SCHEDULED
        )
        .order_by(Maintenance.scheduled_date)
    )

    return list(db.scalars(statement).all())


def update_maintenance(
    db: Session,
    maintenance: Maintenance,
    maintenance_data: MaintenanceUpdate,
) -> Maintenance:

    update_data = maintenance_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(maintenance, field, value)

    db.commit()
    db.refresh(maintenance)

    return maintenance


def delete_maintenance(
    db: Session,
    maintenance: Maintenance,
) -> None:

    db.delete(maintenance)
    db.commit()