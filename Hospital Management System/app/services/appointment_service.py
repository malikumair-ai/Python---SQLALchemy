from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.appointment import Appointment

class AppointmentService:
    @staticmethod
    def create_appointment(
        db: Session,
        patient_id: int,
        doctor_id: int,
        department_id: int,
        appointment_date: datetime,
        reason: str | None = None,
    ) -> Appointment:

        appointment = Appointment(
            patient_id=patient_id,
            doctor_id=doctor_id,
            department_id=department_id,
            appointment_date=appointment_date,
            status="SCHEDULED",
            reason=reason,
        )

        db.add(appointment)
        db.commit()
        db.refresh(appointment)
        return appointment

    @staticmethod
    def get_appointment(db: Session, appointment_id: int,) -> Appointment | None:
        statement = select(Appointment).where(
            Appointment.id == appointment_id
        )
        return db.scalar(statement)

    @staticmethod
    def get_all_appointments(db: Session,) -> list[Appointment]:
        statement = select(Appointment).order_by(
            Appointment.appointment_date
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_patient_appointments(db: Session, patient_id: int,) -> list[Appointment]:
        statement = (
            select(Appointment)
            .where(Appointment.patient_id == patient_id)
            .order_by(Appointment.appointment_date)
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_doctor_appointments(db: Session, doctor_id: int,) -> list[Appointment]:
        statement = (
            select(Appointment)
            .where(Appointment.doctor_id == doctor_id)
            .order_by(Appointment.appointment_date)
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_department_appointments(db: Session, department_id: int,) -> list[Appointment]:
        statement = (
            select(Appointment)
            .where(Appointment.department_id == department_id)
            .order_by(Appointment.appointment_date)
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def update_appointment(
        db: Session,
        appointment_id: int,
        appointment_date: datetime | None = None,
        department_id: int | None = None,
        reason: str | None = None,
    ) -> Appointment | None:

        appointment = db.get(Appointment, appointment_id)
        if not appointment:
            return None

        if appointment_date is not None:
            appointment.appointment_date = appointment_date

        if department_id is not None:
            appointment.department_id = department_id

        if reason is not None:
            appointment.reason = reason

        db.commit()
        db.refresh(appointment)
        return appointment

    @staticmethod
    def complete_appointment(db: Session, appointment_id: int,) -> Appointment | None:
        appointment = db.get(Appointment, appointment_id)
        if not appointment:
            return None

        appointment.status = "COMPLETED"

        db.commit()
        db.refresh(appointment)
        return appointment

    @staticmethod
    def cancel_appointment(db: Session, appointment_id: int,) -> Appointment | None:
        appointment = db.get(Appointment, appointment_id)
        if not appointment:
            return None

        appointment.status = "CANCELLED"

        db.commit()
        db.refresh(appointment)
        return appointment

    @staticmethod
    def mark_no_show(db: Session, appointment_id: int,) -> Appointment | None:
        appointment = db.get(Appointment, appointment_id)
        if not appointment:
            return None

        appointment.status = "NO_SHOW"

        db.commit()
        db.refresh(appointment)
        return appointment

    @staticmethod
    def delete_appointment(db: Session, appointment_id: int,) -> bool:
        appointment = db.get(Appointment, appointment_id)
        if not appointment:
            return False

        db.delete(appointment)
        db.commit()
        return True