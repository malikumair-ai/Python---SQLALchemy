from app.cli.product_cli import ProductCLI
from app.cli.customer_cli import CustomerCLI
from app.cli.order_cli import OrderCLI
from app.cli.shipping_cli import ShippingCLI
from app.cli.payment_cli import PaymentCLI
from app.cli.report_cli import ReportCLI


class MainMenu:

    def __init__(self, db):
        self.db = db

        self.product_cli = ProductCLI(db)
        self.customer_cli = CustomerCLI(db)
        self.order_cli = OrderCLI(db)
        self.shipping_cli = ShippingCLI(db)
        self.payment_cli = PaymentCLI(db)
        self.report_cli = ReportCLI(db)

    def run(self):

        while True:

            print("\n")
            print("=" * 60)
            print("              MAIN MENU")
            print("=" * 60)

            print("1. Product Management")
            print("2. Customer Management")
            print("3. Order Management")
            print("4. Shipping Management")
            print("5. Payment Management")
            print("6. Reports")
            print("7. Exit")

            print("-" * 60)

            choice = input(
                "Enter your choice: "
            ).strip()

            if choice == "1":

                self.product_cli.run()

            elif choice == "2":

                self.customer_cli.run()

            elif choice == "3":

                self.order_cli.run()

            elif choice == "4":

                self.shipping_cli.run()

            elif choice == "5":

                self.payment_cli.run()

            elif choice == "6":

                self.report_cli.run()

            elif choice == "7":

                print(
                    "\nExiting application..."
                )

                break

            else:

                print(
                    "\nInvalid choice. "
                    "Please try again."
                )