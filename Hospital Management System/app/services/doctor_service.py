from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.doctor import Doctor

class DoctorService:
    @staticmethod
    def create_doctor(
        db: Session,
        first_name: str,
        last_name: str,
        department_id: int,
        specialization: str,
        phone: str,
        email: str | None = None,
    ) -> Doctor:

        doctor = Doctor(
            first_name=first_name,
            last_name=last_name,
            department_id=department_id,
            specialization=specialization,
            phone=phone,
            email=email,
        )

        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor

    @staticmethod
    def get_doctor(db: Session, doctor_id: int,) -> Doctor | None:
        statement = select(Doctor).where(
            Doctor.id == doctor_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_doctors(db: Session,) -> list[Doctor]:
        statement = select(Doctor).order_by(Doctor.id)
        return list(db.scalars(statement).all())

    @staticmethod
    def get_doctors_by_department(db: Session, department_id: int,) -> list[Doctor]:
        statement = (
            select(Doctor)
            .where(Doctor.department_id == department_id)
            .order_by(Doctor.id)
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def update_doctor(
        db: Session,
        doctor_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
        department_id: int | None = None,
        specialization: str | None = None,
        phone: str | None = None,
        email: str | None = None,
    ) -> Doctor | None:

        doctor = db.get(Doctor, doctor_id)
        if not doctor:
            return None

        if first_name is not None:
            doctor.first_name = first_name

        if last_name is not None:
            doctor.last_name = last_name

        if department_id is not None:
            doctor.department_id = department_id

        if specialization is not None:
            doctor.specialization = specialization

        if phone is not None:
            doctor.phone = phone

        if email is not None:
            doctor.email = email

        db.commit()
        db.refresh(doctor)
        return doctor

    @staticmethod
    def delete_doctor(db: Session, doctor_id: int,) -> bool:
        doctor = db.get(Doctor, doctor_id)

        if not doctor:
            return False

        db.delete(doctor)
        db.commit()
        return True