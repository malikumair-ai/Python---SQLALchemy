from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.staff import Staff

class StaffService:
    @staticmethod
    def create_staff(
        db: Session,
        first_name: str,
        last_name: str,
        address: str | None,
        phone: str,
        email: str | None,
        department_id: int,
        specialization: str | None = None,
        login_time: datetime | None = None,
        logout_time: datetime | None = None,
    ) -> Staff:

        staff = Staff(
            first_name=first_name,
            last_name=last_name,
            address=address,
            phone=phone,
            email=email,
            department_id=department_id,
            specialization=specialization,
            login_time=login_time,
            logout_time=logout_time,
        )

        db.add(staff)
        db.commit()
        db.refresh(staff)
        return staff

    @staticmethod
    def get_staff(db: Session, staff_id: int,) -> Staff | None:
        statement = select(Staff).where(
            Staff.id == staff_id
        )
        return db.scalar(statement)

    @staticmethod
    def get_all_staff(db: Session,) -> list[Staff]:
        statement = select(Staff).order_by(Staff.id)
        return list(db.scalars(statement).all())

    @staticmethod
    def get_staff_by_department(db: Session, department_id: int,) -> list[Staff]:
        statement = (
            select(Staff)
            .where(Staff.department_id == department_id)
            .order_by(Staff.id)
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def update_staff(
        db: Session,
        staff_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
        address: str | None = None,
        phone: str | None = None,
        email: str | None = None,
        department_id: int | None = None,
        specialization: str | None = None,
    ) -> Staff | None:

        staff = db.get(Staff, staff_id)

        if not staff:
            return None

        if first_name is not None:
            staff.first_name = first_name

        if last_name is not None:
            staff.last_name = last_name

        if address is not None:
            staff.address = address

        if phone is not None:
            staff.phone = phone

        if email is not None:
            staff.email = email

        if department_id is not None:
            staff.department_id = department_id

        if specialization is not None:
            staff.specialization = specialization

        db.commit()
        db.refresh(staff)
        return staff

    @staticmethod
    def record_login(db: Session, staff_id: int,) -> Staff | None:
        staff = db.get(Staff, staff_id)

        if not staff:
            return None

        staff.login_time = datetime.now()
        staff.logout_time = None

        db.commit()
        db.refresh(staff)
        return staff

    @staticmethod
    def record_logout(db: Session, staff_id: int,) -> Staff | None:
        staff = db.get(Staff, staff_id)

        if not staff:
            return None

        staff.logout_time = datetime.now()

        db.commit()
        db.refresh(staff)
        return staff

    @staticmethod
    def delete_staff(db: Session, staff_id: int,) -> bool:
        staff = db.get(Staff, staff_id)

        if not staff:
            return False

        db.delete(staff)
        db.commit()
        return True