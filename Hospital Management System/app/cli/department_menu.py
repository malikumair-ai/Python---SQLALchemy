from app.services.department_service import DepartmentService
from app.schemas.department_schema import DepartmentSchema


def department_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("           DEPARTMENT MANAGEMENT")
        print("=" * 50)

        print("1. Add Department")
        print("2. View Department")
        print("3. View All Departments")
        print("4. Update Department")
        print("5. Delete Department")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_department(db)
        elif choice == "2":
            view_department(db)
        elif choice == "3":
            view_all_departments(db)
        elif choice == "4":
            update_department(db)
        elif choice == "5":
            delete_department(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def add_department(db):
    print("\n" + "-" * 50)
    print("ADD DEPARTMENT")
    print("-" * 50)

    name = input("Name: ").strip()
    description = input("Description: ").strip()

    try:
        department = DepartmentService.create_department(
            db=db,
            name=name,
            description=description or None,
        )
        print(f"\nDepartment created successfully. Department ID: {department.id}")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_department(db):
    print("\n" + "-" * 50)
    print("VIEW DEPARTMENT")
    print("-" * 50)

    try:
        department_id = int(input("Enter Department ID: "))
        department = DepartmentService.get_department(db, department_id)

        if not department:
            print("\nDepartment not found.")
            return

        print(DepartmentSchema.from_model(department))

    except ValueError:
        print("\nDepartment ID must be a number.")


def view_all_departments(db):
    print("\n" + "-" * 50)
    print("ALL DEPARTMENTS")
    print("-" * 50)

    departments = DepartmentService.get_all_departments(db)
    if not departments:
        print("\nNo departments found.")
        return

    for department in departments:
        print(DepartmentSchema.from_model(department))
        print("-" * 50)


def update_department(db):
    print("\n" + "-" * 50)
    print("UPDATE DEPARTMENT")
    print("-" * 50)

    try:
        department_id = int(input("Enter Department ID: "))
        department = DepartmentService.get_department(db, department_id)

        if not department:
            print("\nDepartment not found.")
            return

        print("\nPress Enter to keep the existing value.")

        name = input(f"Name [{department.name}]: ").strip()
        description = input(f"Description [{department.description or ''}]: ").strip()

        DepartmentService.update_department(
            db=db,
            department_id=department_id,
            name=name or None,
            description=description or None,
        )
        print("\nDepartment updated successfully.")

    except ValueError:
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def delete_department(db):
    print("\n" + "-" * 50)
    print("DELETE DEPARTMENT")
    print("-" * 50)

    try:
        department_id = int(input("Enter Department ID: "))
        department = DepartmentService.get_department(db, department_id)

        if not department:
            print("\nDepartment not found.")
            return

        confirmation = input(
            f"Delete department '{department.name}'? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        DepartmentService.delete_department(db, department_id)
        print("\nDepartment deleted successfully.")

    except ValueError:
        print("\nDepartment ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
