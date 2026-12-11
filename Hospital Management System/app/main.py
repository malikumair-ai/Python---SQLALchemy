from app.database.base import Base
from app.database.connection import engine

from app.models.department import Department
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.staff import Staff
from app.models.appointment import Appointment
from app.models.medical_record import MedicalRecord
from app.models.bill import Bill

from app.cli.menu import run


def create_tables():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    create_tables()
    run()