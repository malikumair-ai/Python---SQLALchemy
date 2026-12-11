from decimal import Decimal, InvalidOperation
from app.services.billing_service import BillingService
from app.schemas.bill_schema import BillSchema


def billing_menu(db):
    while True:
        print("\n" + "=" * 50)
        print("            BILLING MANAGEMENT")
        print("=" * 50)

        print("1. Create Bill")
        print("2. View Bill")
        print("3. View All Bills")
        print("4. View Patient Bills")
        print("5. View Unpaid Bills")
        print("6. Make Payment")
        print("7. Delete Bill")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_bill(db)
        elif choice == "2":
            view_bill(db)
        elif choice == "3":
            view_all_bills(db)
        elif choice == "4":
            view_patient_bills(db)
        elif choice == "5":
            view_unpaid_bills(db)
        elif choice == "6":
            make_payment(db)
        elif choice == "7":
            delete_bill(db)
        elif choice == "0":
            break
        else:
            print("\nInvalid choice.")


def create_bill(db):
    print("\n" + "-" * 50)
    print("CREATE BILL")
    print("-" * 50)

    patient_id = input("Patient ID: ").strip()
    appointment_id = input("Appointment ID: ").strip()
    department_id = input("Department ID: ").strip()
    total_amount = input("Total Amount: ").strip()
    description = input("Description: ").strip()

    try:
        bill = BillingService.create_bill(
            db=db,
            patient_id=int(patient_id),
            appointment_id=int(appointment_id),
            department_id=int(department_id),
            total_amount=Decimal(total_amount),
            description=description or None,
        )
        print(f"\nBill created successfully. Bill ID: {bill.id}")

    except (ValueError, InvalidOperation):
        print("\nInvalid input. Check the IDs and amount.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def view_bill(db):
    print("\n" + "-" * 50)
    print("VIEW BILL")
    print("-" * 50)

    try:
        bill_id = int(input("Enter Bill ID: "))
        bill = BillingService.get_bill(db, bill_id)

        if not bill:
            print("\nBill not found.")
            return

        print(BillSchema.from_model(bill))

    except ValueError:
        print("\nBill ID must be a number.")


def view_all_bills(db):
    print("\n" + "-" * 50)
    print("ALL BILLS")
    print("-" * 50)

    bills = BillingService.get_all_bills(db)
    if not bills:
        print("\nNo bills found.")
        return

    for bill in bills:
        print(BillSchema.from_model(bill))
        print("-" * 50)


def view_patient_bills(db):
    print("\n" + "-" * 50)
    print("PATIENT BILLS")
    print("-" * 50)

    try:
        patient_id = int(input("Enter Patient ID: "))
        bills = BillingService.get_patient_bills(db, patient_id)

        if not bills:
            print("\nNo bills found for this patient.")
            return

        for bill in bills:
            print(BillSchema.from_model(bill))
            print("-" * 50)

    except ValueError:
        print("\nPatient ID must be a number.")


def view_unpaid_bills(db):
    print("\n" + "-" * 50)
    print("UNPAID BILLS")
    print("-" * 50)

    bills = BillingService.get_unpaid_bills(db)
    if not bills:
        print("\nNo unpaid bills found.")
        return

    for bill in bills:
        print(BillSchema.from_model(bill))
        print("-" * 50)


def make_payment(db):
    print("\n" + "-" * 50)
    print("MAKE PAYMENT")
    print("-" * 50)

    try:
        bill_id = int(input("Enter Bill ID: "))
        bill = BillingService.get_bill(db, bill_id)

        if not bill:
            print("\nBill not found.")
            return

        remaining = BillingService.get_remaining_amount(bill)
        print(f"Remaining Amount: {remaining}")

        payment_amount = Decimal(input("Payment Amount: ").strip())

        updated_bill = BillingService.make_payment(db, bill_id, payment_amount)
        print(f"\nPayment recorded. Bill status: {updated_bill.status}")

    except (ValueError, InvalidOperation):
        print("\nInvalid input.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")


def delete_bill(db):
    print("\n" + "-" * 50)
    print("DELETE BILL")
    print("-" * 50)

    try:
        bill_id = int(input("Enter Bill ID: "))
        bill = BillingService.get_bill(db, bill_id)

        if not bill:
            print("\nBill not found.")
            return

        confirmation = input(
            f"Delete bill #{bill.id}? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            print("\nDelete operation cancelled.")
            return

        BillingService.delete_bill(db, bill_id)
        print("\nBill deleted successfully.")

    except ValueError:
        print("\nBill ID must be a number.")

    except Exception as error:
        db.rollback()
        print(f"\nError: {error}")
