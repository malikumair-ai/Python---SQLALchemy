from app.services.staff_service import StaffService
from app.services.department_service import DepartmentService
from app.schemas.staff_schema import StaffSchema


def staff_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("             STAFF MANAGEMENT")
        print("=" * 50)

        print("1. Add Staff")
        print("2. View Staff")
        print("3. View All Staff")
        print("4. View Staff By Department")
        print("5. Update Staff")
        print("6. Record Login")
        print("7. Record Logout")
        print("8. Delete Staff")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_staff(db)
        elif choice == "2":
            view_staff(db)
        elif choice == "3":
            view_all_staff(db)
        elif choice == "4":
            view_staff_by_department(db)
        elif choice == "5":
            update_staff(db)
        elif choice == "6":
            record_login(db)
        elif choice == "7":
            record_logout(db)
        elif choice == "8":
            delete_staff(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def add_staff(db):
    print("\n" + "-" * 50)
    print("ADD STAFF")
    print("-" * 50)

    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    address = input("Address: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    department_id = input("Department ID: ").strip()
    specialization = input("Specialization: ").strip()

    try:
        staff = StaffService.create_staff(
            db=db,
            first_name=first_name,
            last_name=last_name,
            address=address or None,
            phone=phone,
            email=email or None,
            department_id=int(department_id),
            specialization=specialization or None,
        )
        print(f"\nStaff created successfully. Staff ID: {staff.id}")

    except ValueError:
        print("\nDepartment ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_staff(db):
    print("\n" + "-" * 50)
    print("VIEW STAFF")
    print("-" * 50)

    try:
        staff_id = int(input("Enter Staff ID: "))
        staff = StaffService.get_staff(db, staff_id)

        if not staff:
            print("\nStaff not found.")
            return

        print(StaffSchema.from_model(staff))

    except ValueError:
        print("\nStaff ID must be a number.")


def view_all_staff(db):
    print("\n" + "-" * 50)
    print("ALL STAFF")
    print("-" * 50)

    staff_list = StaffService.get_all_staff(db)
    if not staff_list:
        print("\nNo staff found.")
        return

    for staff in staff_list:
        print(StaffSchema.from_model(staff))
        print("-" * 50)


def view_staff_by_department(db):
    print("\n" + "-" * 50)
    print("STAFF BY DEPARTMENT")
    print("-" * 50)

    try:
        department_id = int(input("Enter Department ID: "))
        department = DepartmentService.get_department(db, department_id)

        if not department:
            print("\nDepartment not found.")
            return

        staff_list = StaffService.get_staff_by_department(db, department_id)
        if not staff_list:
            print("\nNo staff found in this department.")
            return

        for staff in staff_list:
            print(StaffSchema.from_model(staff))
            print("-" * 50)

    except ValueError:
        print("\nDepartment ID must be a number.")


def update_staff(db):
    print("\n" + "-" * 50)
    print("UPDATE STAFF")
    print("-" * 50)

    try:
        staff_id = int(input("Enter Staff ID: "))
        staff = StaffService.get_staff(db, staff_id)

        if not staff:
            print("\nStaff not found.")
            return

        print("\nPress Enter to keep the existing value.")

        first_name = input(f"First Name [{staff.first_name}]: ").strip()
        last_name = input(f"Last Name [{staff.last_name}]: ").strip()
        address = input(f"Address [{staff.address or ''}]: ").strip()
        phone = input(f"Phone [{staff.phone}]: ").strip()
        email = input(f"Email [{staff.email or ''}]: ").strip()
        department_id = input(f"Department ID [{staff.department_id}]: ").strip()
        specialization = input(f"Specialization [{staff.specialization or ''}]: ").strip()

        StaffService.update_staff(
            db=db,
            staff_id=staff_id,
            first_name=first_name or None,
            last_name=last_name or None,
            address=address or None,
            phone=phone or None,
            email=email or None,
            department_id=int(department_id) if department_id else None,
            specialization=specialization or None,
        )
        print("\nStaff updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def record_login(db):
    print("\n" + "-" * 50)
    print("RECORD LOGIN")
    print("-" * 50)

    try:
        staff_id = int(input("Enter Staff ID: "))
        staff = StaffService.record_login(db, staff_id)

        if not staff:
            print("\nStaff not found.")
            return

        print(f"\nLogin recorded at {staff.login_time}.")

    except ValueError:
        print("\nStaff ID must be a number.")


def record_logout(db):
    print("\n" + "-" * 50)
    print("RECORD LOGOUT")
    print("-" * 50)

    try:
        staff_id = int(input("Enter Staff ID: "))
        staff = StaffService.record_logout(db, staff_id)

        if not staff:
            print("\nStaff not found.")
            return

        print(f"\nLogout recorded at {staff.logout_time}.")

    except ValueError:
        print("\nStaff ID must be a number.")


def delete_staff(db):
    print("\n" + "-" * 50)
    print("DELETE STAFF")
    print("-" * 50)

    try:
        staff_id = int(input("Enter Staff ID: "))
        staff = StaffService.get_staff(db, staff_id)

        if not staff:
            print("\nStaff not found.")
            return

        confirmation = input(
            f"Delete {staff.first_name} {staff.last_name}? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        StaffService.delete_staff(db, staff_id)
        print("\nStaff deleted successfully.")

    except ValueError:
        print("\nStaff ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
