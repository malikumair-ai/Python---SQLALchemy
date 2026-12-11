from app.services.doctor_service import DoctorService
from app.services.department_service import DepartmentService
from app.schemas.doctor_schema import DoctorSchema


def doctor_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("            DOCTOR MANAGEMENT")
        print("=" * 50)

        print("1. Add Doctor")
        print("2. View Doctor")
        print("3. View All Doctors")
        print("4. View Doctors By Department")
        print("5. Update Doctor")
        print("6. Delete Doctor")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_doctor(db)
        elif choice == "2":
            view_doctor(db)
        elif choice == "3":
            view_all_doctors(db)
        elif choice == "4":
            view_doctors_by_department(db)
        elif choice == "5":
            update_doctor(db)
        elif choice == "6":
            delete_doctor(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def add_doctor(db):
    print("\n" + "-" * 50)
    print("ADD DOCTOR")
    print("-" * 50)

    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    department_id = input("Department ID: ").strip()
    specialization = input("Specialization: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    try:
        doctor = DoctorService.create_doctor(
            db=db,
            first_name=first_name,
            last_name=last_name,
            department_id=int(department_id),
            specialization=specialization,
            phone=phone,
            email=email or None,
        )
        print(f"\nDoctor created successfully. Doctor ID: {doctor.id}")

    except ValueError:
        print("\nDepartment ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_doctor(db):
    print("\n" + "-" * 50)
    print("VIEW DOCTOR")
    print("-" * 50)

    try:
        doctor_id = int(input("Enter Doctor ID: "))
        doctor = DoctorService.get_doctor(db, doctor_id)

        if not doctor:
            print("\nDoctor not found.")
            return

        print(DoctorSchema.from_model(doctor))

    except ValueError:
        print("\nDoctor ID must be a number.")


def view_all_doctors(db):
    print("\n" + "-" * 50)
    print("ALL DOCTORS")
    print("-" * 50)

    doctors = DoctorService.get_all_doctors(db)
    if not doctors:
        print("\nNo doctors found.")
        return

    for doctor in doctors:
        print(DoctorSchema.from_model(doctor))
        print("-" * 50)


def view_doctors_by_department(db):
    print("\n" + "-" * 50)
    print("DOCTORS BY DEPARTMENT")
    print("-" * 50)

    try:
        department_id = int(input("Enter Department ID: "))
        department = DepartmentService.get_department(db, department_id)

        if not department:
            print("\nDepartment not found.")
            return

        doctors = DoctorService.get_doctors_by_department(db, department_id)
        if not doctors:
            print("\nNo doctors found in this department.")
            return

        for doctor in doctors:
            print(DoctorSchema.from_model(doctor))
            print("-" * 50)

    except ValueError:
        print("\nDepartment ID must be a number.")


def update_doctor(db):
    print("\n" + "-" * 50)
    print("UPDATE DOCTOR")
    print("-" * 50)

    try:
        doctor_id = int(input("Enter Doctor ID: "))
        doctor = DoctorService.get_doctor(db, doctor_id)

        if not doctor:
            print("\nDoctor not found.")
            return

        print("\nPress Enter to keep the existing value.")

        first_name = input(f"First Name [{doctor.first_name}]: ").strip()
        last_name = input(f"Last Name [{doctor.last_name}]: ").strip()
        department_id = input(f"Department ID [{doctor.department_id}]: ").strip()
        specialization = input(f"Specialization [{doctor.specialization}]: ").strip()
        phone = input(f"Phone [{doctor.phone}]: ").strip()
        email = input(f"Email [{doctor.email or ''}]: ").strip()

        DoctorService.update_doctor(
            db=db,
            doctor_id=doctor_id,
            first_name=first_name or None,
            last_name=last_name or None,
            department_id=int(department_id) if department_id else None,
            specialization=specialization or None,
            phone=phone or None,
            email=email or None,
        )
        print("\nDoctor updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def delete_doctor(db):
    print("\n" + "-" * 50)
    print("DELETE DOCTOR")
    print("-" * 50)

    try:
        doctor_id = int(input("Enter Doctor ID: "))
        doctor = DoctorService.get_doctor(db, doctor_id)

        if not doctor:
            print("\nDoctor not found.")
            return

        confirmation = input(
            f"Delete Dr. {doctor.first_name} {doctor.last_name}? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        DoctorService.delete_doctor(db, doctor_id)
        print("\nDoctor deleted successfully.")

    except ValueError:
        print("\nDoctor ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
