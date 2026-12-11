from datetime import datetime
from app.services.patient_service import PatientService
from app.schemas.patient_schema import PatientSchema

def patient_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("           PATIENT MANAGEMENT")
        print("=" * 50)

        print("1. Add Patient")
        print("2. View Patient")
        print("3. View All Patients")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            add_patient(db)

        elif choice == "2":
            view_patient(db)

        elif choice == "3":
            view_all_patients(db)

        elif choice == "4":
            update_patient(db)

        elif choice == "5":
            delete_patient(db)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice.")

def add_patient(db):
    print("\n" + "-" * 50)
    print("ADD PATIENT")
    print("-" * 50)

    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    address = input("Address: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    gender = input("Gender (MALE/FEMALE/OTHER): ").strip().upper()
    date_of_birth_input = input("Date of Birth (YYYY-MM-DD): ").strip()
    try:
        date_of_birth = datetime.strptime(
            date_of_birth_input,
            "%Y-%m-%d"
        ).date()

        patient = PatientService.create_patient(
            db=db,
            first_name=first_name,
            last_name=last_name,
            address=address or None,
            phone=phone,
            email=email or None,
            gender=gender,
            date_of_birth=date_of_birth,
        )

        print(
            f"\nPatient created successfully. "
            f"Patient ID: {patient.id}"
        )

    except ValueError:
        print("\nInvalid date format.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")

def view_patient(db):
    print("\n" + "-" * 50)
    print("VIEW PATIENT")
    print("-" * 50)

    try:
        patient_id = int(
            input("Enter Patient ID: ")
        )

        patient = PatientService.get_patient(
            db,
            patient_id
        )

        if not patient:
            print("\nPatient not found.")
            return
        print(PatientSchema.from_model(patient))

    except ValueError:
        print("\nPatient ID must be a number.")

def view_all_patients(db):
    print("\n" + "-" * 50)
    print("ALL PATIENTS")
    print("-" * 50)
    patients = PatientService.get_all_patients(db)

    if not patients:
        print("\nNo patients found.")
        return

    for patient in patients:
        print(PatientSchema.from_model(patient))
        print("-" * 50)


def update_patient(db):
    print("\n" + "-" * 50)
    print("UPDATE PATIENT")
    print("-" * 50)

    try:
        patient_id = int(input("Enter Patient ID: "))
        patient = PatientService.get_patient(
            db,
            patient_id
        )

        if not patient:
            print("\nPatient not found.")
            return

        print("\nPress Enter to keep the existing value.")

        first_name = input(f"First Name [{patient.first_name}]: ").strip()
        last_name = input(f"Last Name [{patient.last_name}]: ").strip()
        address = input(f"Address [{patient.address or ''}]: ").strip()
        phone = input(f"Phone [{patient.phone}]: ").strip()
        email = input(f"Email [{patient.email or ''}]: ").strip()
        gender = input(f"Gender [{patient.gender}]: ").strip().upper()
        dob_input = input(f"Date of Birth [{patient.date_of_birth}]: ").strip()
        date_of_birth = None
        if dob_input:
            date_of_birth = datetime.strptime(
                dob_input,
                "%Y-%m-%d"
            ).date()

        updated_patient = PatientService.update_patient(
            db=db,
            patient_id=patient_id,
            first_name=first_name or None,
            last_name=last_name or None,
            address=address or None,
            phone=phone or None,
            email=email or None,
            gender=gender or None,
            date_of_birth=date_of_birth,
        )

        if updated_patient:
            print("\nPatient updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")

def delete_patient(db):
    print("\n" + "-" * 50)
    print("DELETE PATIENT")
    print("-" * 50)

    try:
        patient_id = int(input("Enter Patient ID: "))
        patient = PatientService.get_patient(
            db,
            patient_id
        )

        if not patient:
            print("\nPatient not found.")
            return

        print(
            f"\nPatient: "
            f"{patient.first_name} {patient.last_name}"
        )

        confirmation = input(
            "Are you sure you want to delete this patient? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        deleted = PatientService.delete_patient(
            db,
            patient_id
        )

        if deleted:
            print("\nPatient deleted successfully.")

    except ValueError:
        print("\nPatient ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")