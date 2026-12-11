from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.medical_record import MedicalRecord

class MedicalRecordService:
    @staticmethod
    def create_medical_record(
        db: Session,
        patient_id: int,
        doctor_id: int,
        appointment_id: int,
        diagnosis: str,
        treatment: str | None = None,
        plan: str | None = None,
        medication: str | None = None,
        notes: str | None = None,
    ) -> MedicalRecord:
        
        medical_record = MedicalRecord(
            patient_id=patient_id,
            doctor_id=doctor_id,
            appointment_id=appointment_id,
            diagnosis=diagnosis,
            treatment=treatment,
            plan=plan,
            medication=medication,
            notes=notes,
            created_at=datetime.utcnow(),
        )

        db.add(medical_record)
        db.commit()
        db.refresh(medical_record)
        return medical_record

    @staticmethod
    def get_medical_record(db: Session, record_id: int,) -> MedicalRecord | None:
        statement = select(MedicalRecord).where(
            MedicalRecord.id == record_id
        )
        return db.scalar(statement)

    @staticmethod
    def get_all_medical_records(db: Session,) -> list[MedicalRecord]:
        statement = select(MedicalRecord).order_by(
            MedicalRecord.created_at.desc()
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_patient_medical_history(db: Session, patient_id: int,) -> list[MedicalRecord]:
        statement = (
            select(MedicalRecord)
            .where(MedicalRecord.patient_id == patient_id)
            .order_by(MedicalRecord.created_at.desc())
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def get_doctor_medical_records(db: Session, doctor_id: int,) -> list[MedicalRecord]:
        statement = (
            select(MedicalRecord)
            .where(MedicalRecord.doctor_id == doctor_id)
            .order_by(MedicalRecord.created_at.desc())
        )
        return list(db.scalars(statement).all())

    @staticmethod
    def update_medical_record(
        db: Session,
        record_id: int,
        diagnosis: str | None = None,
        treatment: str | None = None,
        plan: str | None = None,
        medication: str | None = None,
        notes: str | None = None,
    ) -> MedicalRecord | None:

        medical_record = db.get(MedicalRecord, record_id)
        if not medical_record:
            return None

        if diagnosis is not None:
            medical_record.diagnosis = diagnosis

        if treatment is not None:
            medical_record.treatment = treatment

        if plan is not None:
            medical_record.plan = plan

        if medication is not None:
            medical_record.medication = medication

        if notes is not None:
            medical_record.notes = notes

        db.commit()
        db.refresh(medical_record)
        return medical_record

    @staticmethod
    def delete_medical_record(db: Session, record_id: int,) -> bool:
        medical_record = db.get(MedicalRecord, record_id)
        if not medical_record:
            return False

        db.delete(medical_record)
        db.commit()
        return True