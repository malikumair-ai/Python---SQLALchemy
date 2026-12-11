from app.services.order_service import OrderService
from app.services.payment_service import PaymentService
from app.schemas.payment import PaymentCreate, PaymentUpdate


class PaymentCLI:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n")
            print("=" * 50)
            print("          PAYMENT MANAGEMENT")
            print("=" * 50)

            print("1. Create Payment")
            print("2. View Payment")
            print("3. View Payment by Order")
            print("4. View All Payments")
            print("5. Update Payment")
            print("6. Refund Payment")
            print("7. Back")

            print("-" * 50)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.create_payment()

                elif choice == "2":
                    self.view_payment()

                elif choice == "3":
                    self.view_payment_by_order()

                elif choice == "4":
                    self.view_all_payments()

                elif choice == "5":
                    self.update_payment()

                elif choice == "6":
                    self.refund_payment()

                elif choice == "7":
                    break

                else:
                    print("\nInvalid choice.")

            except ValueError as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    # ==================================================
    # CREATE PAYMENT
    # ==================================================

    def create_payment(self):

        print("\n========== CREATE PAYMENT ==========")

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
            f"\nOrder ID     : {order.id}"
        )

        print(
            f"Order Status : {order.status}"
        )

        print(
            f"Order Total  : {order.total_amount}"
        )

        amount_input = input(
            "\nPayment Amount: "
        ).strip()

        try:
            from decimal import Decimal

            amount = Decimal(amount_input)

        except Exception:
            print("\nInvalid payment amount.")
            return

        payment_date = input(
            "Payment Date (YYYY-MM-DD): "
        ).strip()

        from datetime import datetime

        try:
            payment_date = datetime.strptime(
                payment_date,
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

        payment_data = PaymentCreate(
            order_id=order_id,
            payment_date=payment_date,
            amount=amount,
        )

        payment = PaymentService.create_payment(
            self.db,
            payment_data
        )

        print(
            "\nPayment created successfully!"
        )

        self.display_payment(payment)

    # ==================================================
    # VIEW PAYMENT
    # ==================================================

    def view_payment(self):

        print("\n========== VIEW PAYMENT ==========")

        payment_id = int(
            input("Payment ID: ").strip()
        )

        payment = PaymentService.get_payment(
            self.db,
            payment_id
        )

        if not payment:
            print("\nPayment not found.")
            return

        self.display_payment(payment)

    # ==================================================
    # VIEW PAYMENT BY ORDER
    # ==================================================

    def view_payment_by_order(self):

        print(
            "\n========== PAYMENT BY ORDER =========="
        )

        order_id = int(
            input("Order ID: ").strip()
        )

        payment = PaymentService.get_payment_by_order(
            self.db,
            order_id
        )

        if not payment:
            print(
                "\nNo payment found for this order."
            )
            return

        self.display_payment(payment)

    # ==================================================
    # VIEW ALL PAYMENTS
    # ==================================================

    def view_all_payments(self):

        print(
            "\n========== ALL PAYMENTS =========="
        )

        payments = PaymentService.get_all_payments(
            self.db
        )

        if not payments:
            print(
                "\nNo payments found."
            )
            return

        self.display_payment_table(payments)

    # ==================================================
    # UPDATE PAYMENT
    # ==================================================

    def update_payment(self):

        print(
            "\n========== UPDATE PAYMENT =========="
        )

        payment_id = int(
            input("Payment ID: ").strip()
        )

        payment = PaymentService.get_payment(
            self.db,
            payment_id
        )

        if not payment:
            print(
                "\nPayment not found."
            )
            return

        self.display_payment(payment)

        print(
            "\nPress Enter to keep current value."
        )

        amount_input = input(
            f"Amount [{payment.amount}]: "
        ).strip()

        payment_date_input = input(
            f"Payment Date [{payment.payment_date}]: "
        ).strip()

        status = input(
            f"Status [{payment.status}]: "
        ).strip()

        update_data = {}

        # ------------------------------------------
        # Amount
        # ------------------------------------------

        if amount_input:

            from decimal import Decimal

            try:
                amount = Decimal(
                    amount_input
                )

            except Exception:
                print(
                    "\nInvalid amount."
                )
                return

            update_data["amount"] = amount

        # ------------------------------------------
        # Payment Date
        # ------------------------------------------

        if payment_date_input:

            from datetime import datetime

            try:
                payment_date = datetime.strptime(
                    payment_date_input,
                    "%Y-%m-%d"
                ).date()

            except ValueError:
                print(
                    "\nInvalid date format."
                )
                return

            update_data["payment_date"] = payment_date

        # ------------------------------------------
        # Status
        # ------------------------------------------

        if status:
            update_data["status"] = status

        if not update_data:
            print(
                "\nNo changes made."
            )
            return

        payment_data = PaymentUpdate(
            **update_data
        )

        updated_payment = PaymentService.update_payment(
            self.db,
            payment_id,
            payment_data
        )

        print(
            "\nPayment updated successfully!"
        )

        self.display_payment(
            updated_payment
        )

    # ==================================================
    # REFUND PAYMENT
    # ==================================================

    def refund_payment(self):

        print(
            "\n========== REFUND PAYMENT =========="
        )

        payment_id = int(
            input("Payment ID: ").strip()
        )

        payment = PaymentService.get_payment(
            self.db,
            payment_id
        )

        if not payment:
            print(
                "\nPayment not found."
            )
            return

        self.display_payment(payment)

        confirmation = input(
            "\nAre you sure you want to refund this payment? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print(
                "\nRefund cancelled."
            )
            return

        refunded_payment = (
            PaymentService.mark_as_refunded(
                self.db,
                payment_id
            )
        )

        print(
            "\nPayment refunded successfully!"
        )

        self.display_payment(
            refunded_payment
        )

    # ==================================================
    # DISPLAY SINGLE PAYMENT
    # ==================================================

    @staticmethod
    def display_payment(payment):

        print("\n" + "-" * 50)

        print(
            f"Payment ID   : {payment.id}"
        )

        print(
            f"Order ID     : {payment.order_id}"
        )

        print(
            f"Payment Date : {payment.payment_date}"
        )

        print(
            f"Amount       : {payment.amount}"
        )

        print(
            f"Status       : {payment.status}"
        )

        print("-" * 50)

    # ==================================================
    # DISPLAY PAYMENT TABLE
    # ==================================================

    @staticmethod
    def display_payment_table(payments):

        print("\n" + "-" * 80)

        print(
            f"{'ID':<8}"
            f"{'Order ID':<12}"
            f"{'Date':<18}"
            f"{'Amount':<18}"
            f"{'Status':<15}"
        )

        print("-" * 80)

        for payment in payments:

            print(
                f"{payment.id:<8}"
                f"{payment.order_id:<12}"
                f"{str(payment.payment_date):<18}"
                f"{str(payment.amount):<18}"
                f"{payment.status:<15}"
            )

        print("-" * 80)