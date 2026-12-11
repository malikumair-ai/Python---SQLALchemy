from app.services.medical_record_service import MedicalRecordService
from app.schemas.medical_record_schema import MedicalRecordSchema


def medical_record_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("            MEDICAL RECORDS")
        print("=" * 50)

        print("1. Add Medical Record")
        print("2. View Medical Record")
        print("3. View All Medical Records")
        print("4. View Patient Medical History")
        print("5. View Doctor Medical Records")
        print("6. Update Medical Record")
        print("7. Delete Medical Record")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_medical_record(db)
        elif choice == "2":
            view_medical_record(db)
        elif choice == "3":
            view_all_medical_records(db)
        elif choice == "4":
            view_patient_medical_history(db)
        elif choice == "5":
            view_doctor_medical_records(db)
        elif choice == "6":
            update_medical_record(db)
        elif choice == "7":
            delete_medical_record(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def add_medical_record(db):
    print("\n" + "-" * 50)
    print("ADD MEDICAL RECORD")
    print("-" * 50)

    patient_id = input("Patient ID: ").strip()
    doctor_id = input("Doctor ID: ").strip()
    appointment_id = input("Appointment ID: ").strip()
    diagnosis = input("Diagnosis: ").strip()
    treatment = input("Treatment: ").strip()
    plan = input("Plan: ").strip()
    medication = input("Medication: ").strip()
    notes = input("Notes: ").strip()

    try:
        record = MedicalRecordService.create_medical_record(
            db=db,
            patient_id=int(patient_id),
            doctor_id=int(doctor_id),
            appointment_id=int(appointment_id),
            diagnosis=diagnosis,
            treatment=treatment or None,
            plan=plan or None,
            medication=medication or None,
            notes=notes or None,
        )
        print(f"\nMedical record created successfully. Record ID: {record.id}")

    except ValueError:
        print("\nPatient ID, Doctor ID and Appointment ID must be numbers.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_medical_record(db):
    print("\n" + "-" * 50)
    print("VIEW MEDICAL RECORD")
    print("-" * 50)

    try:
        record_id = int(input("Enter Record ID: "))
        record = MedicalRecordService.get_medical_record(db, record_id)

        if not record:
            print("\nMedical record not found.")
            return

        print(MedicalRecordSchema.from_model(record))

    except ValueError:
        print("\nRecord ID must be a number.")


def view_all_medical_records(db):
    print("\n" + "-" * 50)
    print("ALL MEDICAL RECORDS")
    print("-" * 50)

    records = MedicalRecordService.get_all_medical_records(db)
    if not records:
        print("\nNo medical records found.")
        return

    for record in records:
        print(MedicalRecordSchema.from_model(record))
        print("-" * 50)


def view_patient_medical_history(db):
    print("\n" + "-" * 50)
    print("PATIENT MEDICAL HISTORY")
    print("-" * 50)

    try:
        patient_id = int(input("Enter Patient ID: "))
        records = MedicalRecordService.get_patient_medical_history(db, patient_id)

        if not records:
            print("\nNo medical records found for this patient.")
            return

        for record in records:
            print(MedicalRecordSchema.from_model(record))
            print("-" * 50)

    except ValueError:
        print("\nPatient ID must be a number.")


def view_doctor_medical_records(db):
    print("\n" + "-" * 50)
    print("DOCTOR MEDICAL RECORDS")
    print("-" * 50)

    try:
        doctor_id = int(input("Enter Doctor ID: "))
        records = MedicalRecordService.get_doctor_medical_records(db, doctor_id)

        if not records:
            print("\nNo medical records found for this doctor.")
            return

        for record in records:
            print(MedicalRecordSchema.from_model(record))
            print("-" * 50)

    except ValueError:
        print("\nDoctor ID must be a number.")


def update_medical_record(db):
    print("\n" + "-" * 50)
    print("UPDATE MEDICAL RECORD")
    print("-" * 50)

    try:
        record_id = int(input("Enter Record ID: "))
        record = MedicalRecordService.get_medical_record(db, record_id)

        if not record:
            print("\nMedical record not found.")
            return

        print("\nPress Enter to keep the existing value.")

        diagnosis = input(f"Diagnosis [{record.diagnosis}]: ").strip()
        treatment = input(f"Treatment [{record.treatment or ''}]: ").strip()
        plan = input(f"Plan [{record.plan or ''}]: ").strip()
        medication = input(f"Medication [{record.medication or ''}]: ").strip()
        notes = input(f"Notes [{record.notes or ''}]: ").strip()

        MedicalRecordService.update_medical_record(
            db=db,
            record_id=record_id,
            diagnosis=diagnosis or None,
            treatment=treatment or None,
            plan=plan or None,
            medication=medication or None,
            notes=notes or None,
        )
        print("\nMedical record updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def delete_medical_record(db):
    print("\n" + "-" * 50)
    print("DELETE MEDICAL RECORD")
    print("-" * 50)

    try:
        record_id = int(input("Enter Record ID: "))
        record = MedicalRecordService.get_medical_record(db, record_id)

        if not record:
            print("\nMedical record not found.")
            return

        confirmation = input(
            f"Delete record #{record.id}? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        MedicalRecordService.delete_medical_record(db, record_id)
        print("\nMedical record deleted successfully.")

    except ValueError:
        print("\nRecord ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
