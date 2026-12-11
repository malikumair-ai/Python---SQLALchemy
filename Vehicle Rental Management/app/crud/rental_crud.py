from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.rental import Rental, RentalStatus
from app.schemas.rental import RentalCreate, RentalUpdate


def create_rental(
    db: Session,
    rental_data: RentalCreate,
) -> Rental:

    rental = Rental(
        customer_id=rental_data.customer_id,
        vehicle_id=rental_data.vehicle_id,
        start_date=rental_data.start_date,
        end_date=rental_data.end_date,
        pickup_location=rental_data.pickup_location,
        drop_location=rental_data.drop_location,
        amount=rental_data.amount,
        status=rental_data.status,
    )

    db.add(rental)
    db.commit()
    db.refresh(rental)

    return rental


def get_rental(
    db: Session,
    rental_id: int,
) -> Rental | None:

    return db.get(Rental, rental_id)


def get_all_rentals(
    db: Session,
) -> list[Rental]:

    statement = select(Rental).order_by(Rental.rental_id)

    return list(db.scalars(statement).all())


def get_customer_rentals(
    db: Session,
    customer_id: int,
) -> list[Rental]:

    statement = (
        select(Rental)
        .where(Rental.customer_id == customer_id)
        .order_by(Rental.start_date.desc())
    )

    return list(db.scalars(statement).all())


def get_vehicle_rentals(
    db: Session,
    vehicle_id: int,
) -> list[Rental]:

    statement = (
        select(Rental)
        .where(Rental.vehicle_id == vehicle_id)
        .order_by(Rental.start_date.desc())
    )

    return list(db.scalars(statement).all())


def get_active_rentals(
    db: Session,
) -> list[Rental]:

    statement = (
        select(Rental)
        .where(Rental.status == RentalStatus.ACTIVE)
        .order_by(Rental.start_date)
    )

    return list(db.scalars(statement).all())


def update_rental(
    db: Session,
    rental: Rental,
    rental_data: RentalUpdate,
) -> Rental:

    update_data = rental_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(rental, field, value)

    db.commit()
    db.refresh(rental)

    return rental


def delete_rental(
    db: Session,
    rental: Rental,
) -> None:

    db.delete(rental)
    db.commit()