from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.patient import Patient

class PatientService:
    @staticmethod
    def create_patient(
        db: Session,
        first_name: str,
        last_name: str,
        address: str | None,
        phone: str,
        email: str | None,
        gender: str,
        date_of_birth: date,
    ) -> Patient:

        patient = Patient(
            first_name=first_name,
            last_name=last_name,
            address=address,
            phone=phone,
            email=email,
            gender=gender,
            date_of_birth=date_of_birth,
        )

        db.add(patient)
        db.commit()
        db.refresh(patient)
        return patient

    @staticmethod
    def get_patient(db: Session, patient_id: int,) -> Patient | None:

        statement = select(Patient).where(
            Patient.id == patient_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_patients(db: Session,) -> list[Patient]:

        statement = select(Patient).order_by(Patient.id)
        return list(db.scalars(statement).all())

    @staticmethod
    def update_patient(
        db: Session,
        patient_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
        address: str | None = None,
        phone: str | None = None,
        email: str | None = None,
        gender: str | None = None,
        date_of_birth: date | None = None,
    ) -> Patient | None:
        patient = db.get(Patient, patient_id)

        if not patient:
            return None

        if first_name is not None:
            patient.first_name = first_name

        if last_name is not None:
            patient.last_name = last_name

        if address is not None:
            patient.address = address

        if phone is not None:
            patient.phone = phone

        if email is not None:
            patient.email = email

        if gender is not None:
            patient.gender = gender

        if date_of_birth is not None:
            patient.date_of_birth = date_of_birth

        db.commit()
        db.refresh(patient)
        return patient

    @staticmethod
    def delete_patient(db: Session, patient_id: int,) -> bool:
        patient = db.get(Patient, patient_id)

        if not patient:
            return False

        db.delete(patient)
        db.commit()
        return True