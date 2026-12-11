from datetime import datetime
from app.services.appointment_service import AppointmentService
from app.schemas.appointment_schema import AppointmentSchema


def appointment_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("          APPOINTMENT MANAGEMENT")
        print("=" * 50)

        print("1. Book Appointment")
        print("2. View Appointment")
        print("3. View All Appointments")
        print("4. View Patient Appointments")
        print("5. View Doctor Appointments")
        print("6. Update Appointment")
        print("7. Complete Appointment")
        print("8. Cancel Appointment")
        print("9. Mark No-Show")
        print("10. Delete Appointment")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            book_appointment(db)
        elif choice == "2":
            view_appointment(db)
        elif choice == "3":
            view_all_appointments(db)
        elif choice == "4":
            view_patient_appointments(db)
        elif choice == "5":
            view_doctor_appointments(db)
        elif choice == "6":
            update_appointment(db)
        elif choice == "7":
            change_status(db, AppointmentService.complete_appointment, "completed")
        elif choice == "8":
            change_status(db, AppointmentService.cancel_appointment, "cancelled")
        elif choice == "9":
            change_status(db, AppointmentService.mark_no_show, "marked as no-show")
        elif choice == "10":
            delete_appointment(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def book_appointment(db):
    print("\n" + "-" * 50)
    print("BOOK APPOINTMENT")
    print("-" * 50)

    patient_id = input("Patient ID: ").strip()
    doctor_id = input("Doctor ID: ").strip()
    department_id = input("Department ID: ").strip()
    date_input = input("Appointment Date (YYYY-MM-DD HH:MM): ").strip()
    reason = input("Reason: ").strip()

    try:
        appointment_date = datetime.strptime(date_input, "%Y-%m-%d %H:%M")

        appointment = AppointmentService.create_appointment(
            db=db,
            patient_id=int(patient_id),
            doctor_id=int(doctor_id),
            department_id=int(department_id),
            appointment_date=appointment_date,
            reason=reason or None,
        )
        print(f"\nAppointment booked successfully. Appointment ID: {appointment.id}")

    except ValueError:
        print("\nInvalid input. Check the IDs and date format.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_appointment(db):
    print("\n" + "-" * 50)
    print("VIEW APPOINTMENT")
    print("-" * 50)

    try:
        appointment_id = int(input("Enter Appointment ID: "))
        appointment = AppointmentService.get_appointment(db, appointment_id)

        if not appointment:
            print("\nAppointment not found.")
            return

        print(AppointmentSchema.from_model(appointment))

    except ValueError:
        print("\nAppointment ID must be a number.")


def view_all_appointments(db):
    print("\n" + "-" * 50)
    print("ALL APPOINTMENTS")
    print("-" * 50)

    appointments = AppointmentService.get_all_appointments(db)
    if not appointments:
        print("\nNo appointments found.")
        return

    for appointment in appointments:
        print(AppointmentSchema.from_model(appointment))
        print("-" * 50)


def view_patient_appointments(db):
    print("\n" + "-" * 50)
    print("PATIENT APPOINTMENTS")
    print("-" * 50)

    try:
        patient_id = int(input("Enter Patient ID: "))
        appointments = AppointmentService.get_patient_appointments(db, patient_id)

        if not appointments:
            print("\nNo appointments found for this patient.")
            return

        for appointment in appointments:
            print(AppointmentSchema.from_model(appointment))
            print("-" * 50)

    except ValueError:
        print("\nPatient ID must be a number.")


def view_doctor_appointments(db):
    print("\n" + "-" * 50)
    print("DOCTOR APPOINTMENTS")
    print("-" * 50)

    try:
        doctor_id = int(input("Enter Doctor ID: "))
        appointments = AppointmentService.get_doctor_appointments(db, doctor_id)

        if not appointments:
            print("\nNo appointments found for this doctor.")
            return

        for appointment in appointments:
            print(AppointmentSchema.from_model(appointment))
            print("-" * 50)

    except ValueError:
        print("\nDoctor ID must be a number.")


def update_appointment(db):
    print("\n" + "-" * 50)
    print("UPDATE APPOINTMENT")
    print("-" * 50)

    try:
        appointment_id = int(input("Enter Appointment ID: "))
        appointment = AppointmentService.get_appointment(db, appointment_id)

        if not appointment:
            print("\nAppointment not found.")
            return

        print("\nPress Enter to keep the existing value.")

        date_input = input(f"Date [{appointment.appointment_date}] (YYYY-MM-DD HH:MM): ").strip()
        department_id = input(f"Department ID [{appointment.department_id}]: ").strip()
        reason = input(f"Reason [{appointment.reason or ''}]: ").strip()

        appointment_date = None
        if date_input:
            appointment_date = datetime.strptime(date_input, "%Y-%m-%d %H:%M")

        AppointmentService.update_appointment(
            db=db,
            appointment_id=appointment_id,
            appointment_date=appointment_date,
            department_id=int(department_id) if department_id else None,
            reason=reason or None,
        )
        print("\nAppointment updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def change_status(db, service_method, action_label):
    print("\n" + "-" * 50)
    print("UPDATE APPOINTMENT STATUS")
    print("-" * 50)

    try:
        appointment_id = int(input("Enter Appointment ID: "))
        appointment = service_method(db, appointment_id)

        if not appointment:
            print("\nAppointment not found.")
            return

        print(f"\nAppointment {action_label} successfully.")

    except ValueError:
        print("\nAppointment ID must be a number.")


def delete_appointment(db):
    print("\n" + "-" * 50)
    print("DELETE APPOINTMENT")
    print("-" * 50)

    try:
        appointment_id = int(input("Enter Appointment ID: "))
        appointment = AppointmentService.get_appointment(db, appointment_id)

        if not appointment:
            print("\nAppointment not found.")
            return

        confirmation = input(
            f"Delete appointment #{appointment.id}? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        AppointmentService.delete_appointment(db, appointment_id)
        print("\nAppointment deleted successfully.")

    except ValueError:
        print("\nAppointment ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
