from app.database.connection import SessionLocal
from app.cli.patient_menu import patient_menu
from app.cli.doctor_menu import doctor_menu
from app.cli.staff_menu import staff_menu
from app.cli.department_menu import department_menu
from app.cli.appointment_menu import appointment_menu
from app.cli.medical_record_menu import medical_record_menu
from app.cli.billing_menu import billing_menu


def main_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("       HOSPITAL MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Patient Management")
        print("2. Doctor Management")
        print("3. Staff Management")
        print("4. Department Management")
        print("5. Appointment Management")
        print("6. Medical Records")
        print("7. Billing Management")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            patient_menu(db)
        elif choice == "2":
            doctor_menu(db)
        elif choice == "3":
            staff_menu(db)
        elif choice == "4":
            department_menu(db)
        elif choice == "5":
            appointment_menu(db)
        elif choice == "6":
            medical_record_menu(db)
        elif choice == "7":
            billing_menu(db)
        elif choice == "0":
            print("\nExiting Hospital Management System...")
            break
        else:
            print("\nInvalid choice. Please try again.")


def run():
    db = SessionLocal()

    try:
        main_menu(db)
    finally:
        db.close()
