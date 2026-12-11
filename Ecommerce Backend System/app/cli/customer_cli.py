from app.schemas.customer import CustomerCreate, CustomerUpdate
from app.services.customer_service import CustomerService


class CustomerCLI:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n")
            print("=" * 45)
            print("       CUSTOMER MANAGEMENT")
            print("=" * 45)

            print("1. Add Customer")
            print("2. View Customer")
            print("3. View All Customers")
            print("4. Search Customer")
            print("5. Update Customer")
            print("6. Delete Customer")
            print("7. Customer Order History")
            print("8. Back")

            print("-" * 45)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.add_customer()

                elif choice == "2":
                    self.view_customer()

                elif choice == "3":
                    self.view_all_customers()

                elif choice == "4":
                    self.search_customers()

                elif choice == "5":
                    self.update_customer()

                elif choice == "6":
                    self.delete_customer()

                elif choice == "7":
                    self.order_history()

                elif choice == "8":
                    break

                else:
                    print("\nInvalid choice.")

            except ValueError as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    # ==================================================
    # ADD CUSTOMER
    # ==================================================

    def add_customer(self):

        print("\n========== ADD CUSTOMER ==========")

        name = input("Customer Name: ").strip()

        email = input("Email: ").strip()

        phone = input("Phone: ").strip()

        address = input("Address: ").strip()

        customer_data = CustomerCreate(
            name=name,
            email=email,
            phone=phone,
            address=address,
        )

        customer = CustomerService.create_customer(
            self.db,
            customer_data
        )

        print("\nCustomer created successfully!")

        self.display_customer(customer)

    # ==================================================
    # VIEW CUSTOMER
    # ==================================================

    def view_customer(self):

        print("\n========== VIEW CUSTOMER ==========")

        customer_id = int(
            input("Customer ID: ").strip()
        )

        customer = CustomerService.get_customer(
            self.db,
            customer_id
        )

        if not customer:
            print("\nCustomer not found.")
            return

        self.display_customer(customer)

    # ==================================================
    # VIEW ALL CUSTOMERS
    # ==================================================

    def view_all_customers(self):

        print("\n========== ALL CUSTOMERS ==========")

        customers = CustomerService.get_all_customers(
            self.db
        )

        if not customers:
            print("\nNo customers found.")
            return

        self.display_customers(customers)

    # ==================================================
    # SEARCH CUSTOMERS
    # ==================================================

    def search_customers(self):

        print("\n========== SEARCH CUSTOMER ==========")

        search_term = input(
            "Enter name or email: "
        ).strip()

        customers = CustomerService.search_customers(
            self.db,
            search_term
        )

        if not customers:
            print("\nNo matching customers found.")
            return

        self.display_customers(customers)

    # ==================================================
    # UPDATE CUSTOMER
    # ==================================================

    def update_customer(self):

        print("\n========== UPDATE CUSTOMER ==========")

        customer_id = int(
            input("Customer ID: ").strip()
        )

        customer = CustomerService.get_customer(
            self.db,
            customer_id
        )

        if not customer:
            print("\nCustomer not found.")
            return

        print("\nPress Enter to keep current value.")

        name = input(
            f"Name [{customer.name}]: "
        ).strip()

        email = input(
            f"Email [{customer.email}]: "
        ).strip()

        phone = input(
            f"Phone [{customer.phone}]: "
        ).strip()

        address = input(
            f"Address [{customer.address}]: "
        ).strip()

        update_data = {}

        if name:
            update_data["name"] = name

        if email:
            update_data["email"] = email

        if phone:
            update_data["phone"] = phone

        if address:
            update_data["address"] = address

        if not update_data:
            print("\nNo changes made.")
            return

        customer_data = CustomerUpdate(
            **update_data
        )

        updated_customer = CustomerService.update_customer(
            self.db,
            customer_id,
            customer_data
        )

        print("\nCustomer updated successfully!")

        self.display_customer(updated_customer)

    # ==================================================
    # DELETE CUSTOMER
    # ==================================================

    def delete_customer(self):

        print("\n========== DELETE CUSTOMER ==========")

        customer_id = int(
            input("Customer ID: ").strip()
        )

        customer = CustomerService.get_customer(
            self.db,
            customer_id
        )

        if not customer:
            print("\nCustomer not found.")
            return

        self.display_customer(customer)

        confirmation = input(
            "\nAre you sure you want to delete this customer? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print("\nDeletion cancelled.")
            return

        deleted = CustomerService.delete_customer(
            self.db,
            customer_id
        )

        if deleted:
            print(
                "\nCustomer deleted successfully!"
            )

        else:
            print("\nCustomer not found.")

    # ==================================================
    # ORDER HISTORY
    # ==================================================

    def order_history(self):

        print("\n========== CUSTOMER ORDER HISTORY ==========")

        customer_id = int(
            input("Customer ID: ").strip()
        )

        customer = CustomerService.get_customer_order_history(
            self.db,
            customer_id
        )

        if not customer:
            print("\nCustomer not found.")
            return

        orders = customer.orders

        if not orders:
            print(
                f"\nNo orders found for {customer.name}."
            )
            return

        print(
            f"\nCustomer: {customer.name}"
        )

        print("-" * 65)

        print(
            f"{'Order ID':<12}"
            f"{'Status':<18}"
            f"{'Total':<15}"
            f"{'Items':<10}"
        )

        print("-" * 65)

        for order in orders:

            print(
                f"{order.id:<12}"
                f"{order.status:<18}"
                f"{str(order.total_amount):<15}"
                f"{len(order.items):<10}"
            )

        print("-" * 65)

    # ==================================================
    # DISPLAY CUSTOMER
    # ==================================================

    @staticmethod
    def display_customer(customer):

        print("\n----------------------------------------")
        print(f"ID      : {customer.id}")
        print(f"Name    : {customer.name}")
        print(f"Email   : {customer.email}")
        print(f"Phone   : {customer.phone}")
        print(f"Address : {customer.address}")
        print("----------------------------------------")

    # ==================================================
    # DISPLAY CUSTOMERS
    # ==================================================

    @staticmethod
    def display_customers(customers):

        print("\n" + "-" * 95)

        print(
            f"{'ID':<6}"
            f"{'Name':<22}"
            f"{'Email':<30}"
            f"{'Phone':<18}"
            f"{'Address':<20}"
        )

        print("-" * 95)

        for customer in customers:

            address = customer.address

            if len(address) > 18:
                address = address[:18] + ".."

            print(
                f"{customer.id:<6}"
                f"{customer.name[:20]:<22}"
                f"{customer.email[:28]:<30}"
                f"{customer.phone[:16]:<18}"
                f"{address:<20}"
            )

        print("-" * 95)