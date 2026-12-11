from decimal import Decimal

from app.schemas.order import OrderCreate, OrderItemCreate
from app.services.customer_service import CustomerService
from app.services.order_service import OrderService
from app.services.product_service import ProductService


class OrderCLI:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n")
            print("=" * 45)
            print("         ORDER MANAGEMENT")
            print("=" * 45)

            print("1. Create Order")
            print("2. View Order")
            print("3. View All Orders")
            print("4. View Customer Orders")
            print("5. Update Order Status")
            print("6. Cancel Order")
            print("7. Back")

            print("-" * 45)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.create_order()

                elif choice == "2":
                    self.view_order()

                elif choice == "3":
                    self.view_all_orders()

                elif choice == "4":
                    self.view_customer_orders()

                elif choice == "5":
                    self.update_order_status()

                elif choice == "6":
                    self.cancel_order()

                elif choice == "7":
                    break

                else:
                    print("\nInvalid choice.")

            except ValueError as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    # ==================================================
    # CREATE ORDER
    # ==================================================

    def create_order(self):

        print("\n========== CREATE ORDER ==========")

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

        print(
            f"\nCustomer: {customer.name}"
        )

        items = []

        while True:

            print("\n--------------------------------")
            print("Add Product")
            print("--------------------------------")

            product_id_input = input(
                "Product ID (0 to finish): "
            ).strip()

            product_id = int(product_id_input)

            if product_id == 0:
                break

            product = ProductService.get_product(
                self.db,
                product_id
            )

            if not product:
                print("\nProduct not found.")
                continue

            print(
                f"\nProduct : {product.name}"
            )

            print(
                f"Price   : {product.price}"
            )

            print(
                f"Stock   : {product.quantity}"
            )

            quantity = int(
                input("Quantity: ").strip()
            )

            if quantity <= 0:
                print(
                    "\nQuantity must be greater than zero."
                )
                continue

            if quantity > product.quantity:
                print(
                    f"\nInsufficient stock."
                    f"\nAvailable: {product.quantity}"
                )
                continue

            # Prevent duplicate products
            existing_item = next(
                (
                    item
                    for item in items
                    if item.product_id == product_id
                ),
                None
            )

            if existing_item:

                new_quantity = (
                    existing_item.quantity + quantity
                )

                if new_quantity > product.quantity:
                    print(
                        "\nTotal requested quantity "
                        "exceeds available stock."
                    )
                    continue

                existing_item.quantity = new_quantity

            else:

                items.append(
                    OrderItemCreate(
                        product_id=product_id,
                        quantity=quantity
                    )
                )

            print(
                "\nProduct added to order."
            )

        if not items:
            print(
                "\nOrder must contain at least one product."
            )
            return

        # ------------------------------------------
        # Order Preview
        # ------------------------------------------

        print("\n")
        print("=" * 70)
        print("                    ORDER SUMMARY")
        print("=" * 70)

        print(
            f"Customer: {customer.name}"
        )

        print("-" * 70)

        total_amount = Decimal("0.00")

        for item in items:

            product = ProductService.get_product(
                self.db,
                item.product_id
            )

            item_total = (
                product.price * item.quantity
            )

            total_amount += item_total

            print(
                f"{product.name:<25}"
                f"Qty: {item.quantity:<6}"
                f"Price: {product.price:<12}"
                f"Total: {item_total}"
            )

        print("-" * 70)

        print(
            f"TOTAL AMOUNT: {total_amount}"
        )

        print("=" * 70)

        confirmation = input(
            "\nConfirm order? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print("\nOrder creation cancelled.")
            return

        # ------------------------------------------
        # Create Order
        # ------------------------------------------

        order_data = OrderCreate(
            customer_id=customer_id,
            items=items
        )

        order = OrderService.create_order(
            self.db,
            order_data
        )

        print(
            "\nOrder created successfully!"
        )

        self.display_order(order)

    # ==================================================
    # VIEW ORDER
    # ==================================================

    def view_order(self):

        print("\n========== VIEW ORDER ==========")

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

        self.display_order(order)

    # ==================================================
    # VIEW ALL ORDERS
    # ==================================================

    def view_all_orders(self):

        print("\n========== ALL ORDERS ==========")

        orders = OrderService.get_all_orders(
            self.db
        )

        if not orders:
            print("\nNo orders found.")
            return

        for order in orders:
            self.display_order(order)

    # ==================================================
    # VIEW CUSTOMER ORDERS
    # ==================================================

    def view_customer_orders(self):

        print("\n========== CUSTOMER ORDERS ==========")

        customer_id = int(
            input("Customer ID: ").strip()
        )

        orders = OrderService.get_customer_orders(
            self.db,
            customer_id
        )

        if not orders:
            print(
                "\nNo orders found for this customer."
            )
            return

        for order in orders:
            self.display_order(order)

    # ==================================================
    # UPDATE ORDER STATUS
    # ==================================================

    def update_order_status(self):

        print("\n========== UPDATE ORDER STATUS ==========")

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
            f"\nCurrent Status: {order.status}"
        )

        print("\nAvailable statuses:")

        print("1. pending")
        print("2. confirmed")
        print("3. processing")
        print("4. shipped")
        print("5. delivered")
        print("6. cancelled")

        status_map = {
            "1": "pending",
            "2": "confirmed",
            "3": "processing",
            "4": "shipped",
            "5": "delivered",
            "6": "cancelled",
        }

        choice = input(
            "\nSelect status: "
        ).strip()

        status = status_map.get(choice)

        if not status:
            print("\nInvalid status.")
            return

        updated_order = OrderService.update_order_status(
            self.db,
            order_id,
            status
        )

        print(
            "\nOrder status updated successfully!"
        )

        self.display_order(updated_order)

    # ==================================================
    # CANCEL ORDER
    # ==================================================

    def cancel_order(self):

        print("\n========== CANCEL ORDER ==========")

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

        self.display_order(order)

        confirmation = input(
            "\nAre you sure you want to cancel this order? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print("\nCancellation aborted.")
            return

        cancelled_order = OrderService.cancel_order(
            self.db,
            order_id
        )

        print(
            "\nOrder cancelled successfully!"
        )

        print(
            "Inventory has been restored."
        )

        self.display_order(cancelled_order)

    # ==================================================
    # DISPLAY ORDER
    # ==================================================

    @staticmethod
    def display_order(order):

        print("\n")
        print("=" * 75)

        print(
            f"Order ID      : {order.id}"
        )

        print(
            f"Customer ID   : {order.customer_id}"
        )

        print(
            f"Status        : {order.status}"
        )

        print(
            f"Total Amount  : {order.total_amount}"
        )

        print("-" * 75)

        print(
            f"{'Product ID':<15}"
            f"{'Quantity':<12}"
            f"{'Unit Price':<15}"
            f"{'Subtotal':<15}"
        )

        print("-" * 75)

        for item in order.items:

            subtotal = (
                item.unit_price * item.quantity
            )

            print(
                f"{item.product_id:<15}"
                f"{item.quantity:<12}"
                f"{str(item.unit_price):<15}"
                f"{str(subtotal):<15}"
            )

        print("=" * 75)