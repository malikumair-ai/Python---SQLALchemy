from datetime import date, datetime

from app.schemas.shipping import ShippingCreate, ShippingUpdate
from app.services.shipping_service import ShippingService
from app.services.order_service import OrderService


class ShippingCLI:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n")
            print("=" * 50)
            print("          SHIPPING MANAGEMENT")
            print("=" * 50)

            print("1. Create Shipping")
            print("2. View Shipping")
            print("3. View Shipping by Order")
            print("4. View All Shipping")
            print("5. Update Shipping")
            print("6. Update Shipping Status")
            print("7. Delete Shipping")
            print("8. Back")

            print("-" * 50)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.create_shipping()

                elif choice == "2":
                    self.view_shipping()

                elif choice == "3":
                    self.view_shipping_by_order()

                elif choice == "4":
                    self.view_all_shipping()

                elif choice == "5":
                    self.update_shipping()

                elif choice == "6":
                    self.update_shipping_status()

                elif choice == "7":
                    self.delete_shipping()

                elif choice == "8":
                    break

                else:
                    print("\nInvalid choice.")

            except ValueError as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    # ==================================================
    # CREATE SHIPPING
    # ==================================================

    def create_shipping(self):

        print("\n========== CREATE SHIPPING ==========")

        order_id = int(
            input("Order ID: ").strip()
        )

        order = OrderService.get_order(
            self.db,
            order_id
        )

        if not order:
            print("\nOrder not found.")
            return

        print(
            f"\nOrder ID : {order.id}"
        )

        print(
            f"Status   : {order.status}"
        )

        print(
            f"Total    : {order.total_amount}"
        )

        address = input(
            "\nShipping Address: "
        ).strip()

        delivery_date_input = input(
            "Expected Delivery Date (YYYY-MM-DD): "
        ).strip()

        try:
            delivery_date = datetime.strptime(
                delivery_date_input,
                "%Y-%m-%d"
            ).date()

        except ValueError:
            print(
                "\nInvalid date format."
            )
            print(
                "Use: YYYY-MM-DD"
            )
            return

        if delivery_date < date.today():
            print(
                "\nDelivery date cannot be in the past."
            )
            return

        shipping_data = ShippingCreate(
            order_id=order_id,
            address=address,
            delivery_date=delivery_date,
        )

        shipping = ShippingService.create_shipping(
            self.db,
            shipping_data
        )

        print(
            "\nShipping created successfully!"
        )

        self.display_shipping(shipping)

    # ==================================================
    # VIEW SHIPPING
    # ==================================================

    def view_shipping(self):

        print("\n========== VIEW SHIPPING ==========")

        shipping_id = int(
            input("Shipping ID: ").strip()
        )

        shipping = ShippingService.get_shipping(
            self.db,
            shipping_id
        )

        if not shipping:
            print("\nShipping record not found.")
            return

        self.display_shipping(shipping)

    # ==================================================
    # VIEW SHIPPING BY ORDER
    # ==================================================

    def view_shipping_by_order(self):

        print(
            "\n========== SHIPPING BY ORDER =========="
        )

        order_id = int(
            input("Order ID: ").strip()
        )

        shipping = ShippingService.get_shipping_by_order(
            self.db,
            order_id
        )

        if not shipping:
            print(
                "\nNo shipping record found for this order."
            )
            return

        self.display_shipping(shipping)

    # ==================================================
    # VIEW ALL SHIPPING
    # ==================================================

    def view_all_shipping(self):

        print(
            "\n========== ALL SHIPPING =========="
        )

        shipping_records = ShippingService.get_all_shipping(
            self.db
        )

        if not shipping_records:
            print(
                "\nNo shipping records found."
            )
            return

        self.display_shipping_table(
            shipping_records
        )

    # ==================================================
    # UPDATE SHIPPING
    # ==================================================

    def update_shipping(self):

        print(
            "\n========== UPDATE SHIPPING =========="
        )

        shipping_id = int(
            input("Shipping ID: ").strip()
        )

        shipping = ShippingService.get_shipping(
            self.db,
            shipping_id
        )

        if not shipping:
            print(
                "\nShipping record not found."
            )
            return

        self.display_shipping(shipping)

        print(
            "\nPress Enter to keep current value."
        )

        address = input(
            f"Address [{shipping.address}]: "
        ).strip()

        delivery_date_input = input(
            f"Delivery Date "
            f"[{shipping.delivery_date}]: "
        ).strip()

        status = input(
            f"Status [{shipping.status}]: "
        ).strip()

        update_data = {}

        if address:
            update_data["address"] = address

        if delivery_date_input:

            try:
                delivery_date = datetime.strptime(
                    delivery_date_input,
                    "%Y-%m-%d"
                ).date()

            except ValueError:
                print(
                    "\nInvalid date format."
                )
                return

            update_data["delivery_date"] = delivery_date

        if status:
            update_data["status"] = status

        if not update_data:
            print(
                "\nNo changes made."
            )
            return

        shipping_data = ShippingUpdate(
            **update_data
        )

        updated_shipping = ShippingService.update_shipping(
            self.db,
            shipping_id,
            shipping_data
        )

        print(
            "\nShipping updated successfully!"
        )

        self.display_shipping(
            updated_shipping
        )

    # ==================================================
    # UPDATE SHIPPING STATUS
    # ==================================================

    def update_shipping_status(self):

        print(
            "\n========== UPDATE SHIPPING STATUS =========="
        )

        shipping_id = int(
            input("Shipping ID: ").strip()
        )

        shipping = ShippingService.get_shipping(
            self.db,
            shipping_id
        )

        if not shipping:
            print(
                "\nShipping record not found."
            )
            return

        print(
            f"\nCurrent Status: {shipping.status}"
        )

        print("\nAvailable statuses:")

        print("1. pending")
        print("2. shipped")
        print("3. in_transit")
        print("4. delivered")
        print("5. cancelled")

        status_map = {
            "1": "pending",
            "2": "shipped",
            "3": "in_transit",
            "4": "delivered",
            "5": "cancelled",
        }

        choice = input(
            "\nSelect status: "
        ).strip()

        status = status_map.get(choice)

        if not status:
            print(
                "\nInvalid status."
            )
            return

        updated_shipping = (
            ShippingService.update_shipping_status(
                self.db,
                shipping_id,
                status
            )
        )

        print(
            "\nShipping status updated successfully!"
        )

        self.display_shipping(
            updated_shipping
        )

    # ==================================================
    # DELETE SHIPPING
    # ==================================================

    def delete_shipping(self):

        print(
            "\n========== DELETE SHIPPING =========="
        )

        shipping_id = int(
            input("Shipping ID: ").strip()
        )

        shipping = ShippingService.get_shipping(
            self.db,
            shipping_id
        )

        if not shipping:
            print(
                "\nShipping record not found."
            )
            return

        self.display_shipping(shipping)

        confirmation = input(
            "\nAre you sure you want to delete this shipping record? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print(
                "\nDeletion cancelled."
            )
            return

        deleted = ShippingService.delete_shipping(
            self.db,
            shipping_id
        )

        if deleted:
            print(
                "\nShipping deleted successfully!"
            )
        else:
            print(
                "\nShipping record not found."
            )

    # ==================================================
    # DISPLAY SINGLE SHIPPING
    # ==================================================

    @staticmethod
    def display_shipping(shipping):

        print("\n" + "-" * 50)

        print(
            f"Shipping ID   : {shipping.id}"
        )

        print(
            f"Order ID      : {shipping.order_id}"
        )

        print(
            f"Address       : {shipping.address}"
        )

        print(
            f"Delivery Date : {shipping.delivery_date}"
        )

        print(
            f"Status        : {shipping.status}"
        )

        print("-" * 50)

    # ==================================================
    # DISPLAY SHIPPING TABLE
    # ==================================================

    @staticmethod
    def display_shipping_table(
        shipping_records
    ):

        print("\n" + "-" * 95)

        print(
            f"{'ID':<8}"
            f"{'Order ID':<12}"
            f"{'Status':<15}"
            f"{'Delivery Date':<18}"
            f"{'Address':<35}"
        )

        print("-" * 95)

        for shipping in shipping_records:

            address = shipping.address

            if len(address) > 33:
                address = address[:33] + ".."

            print(
                f"{shipping.id:<8}"
                f"{shipping.order_id:<12}"
                f"{shipping.status:<15}"
                f"{str(shipping.delivery_date):<18}"
                f"{address:<35}"
            )

        print("-" * 95)