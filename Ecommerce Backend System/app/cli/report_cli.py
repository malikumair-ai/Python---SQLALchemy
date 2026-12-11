from app.services.report_service import ReportService


class ReportCLI:

    def __init__(self, db):
        self.db = db

    def run(self):

        while True:

            print("\n")
            print("=" * 50)
            print("             REPORTS")
            print("=" * 50)

            print("1. Dashboard Summary")
            print("2. Sales Report")
            print("3. Order Status Report")
            print("4. Low Stock Report")
            print("5. Out of Stock Products")
            print("6. Best Selling Products")
            print("7. Customer Purchase Report")
            print("8. Shipping Report")
            print("9. Payment Report")
            print("10. Back")

            print("-" * 50)

            choice = input(
                "Enter your choice: "
            ).strip()

            try:

                if choice == "1":
                    self.dashboard_summary()

                elif choice == "2":
                    self.sales_report()

                elif choice == "3":
                    self.order_status_report()

                elif choice == "4":
                    self.low_stock_report()

                elif choice == "5":
                    self.out_of_stock_products()

                elif choice == "6":
                    self.best_selling_products()

                elif choice == "7":
                    self.customer_purchase_report()

                elif choice == "8":
                    self.shipping_report()

                elif choice == "9":
                    self.payment_report()

                elif choice == "10":
                    break

                else:
                    print(
                        "\nInvalid choice."
                    )

            except ValueError as error:

                print(
                    f"\nError: {error}"
                )

            except Exception as error:

                print(
                    f"\nUnexpected error: {error}"
                )

    # ==================================================
    # DASHBOARD SUMMARY
    # ==================================================

    def dashboard_summary(self):

        print(
            "\n========== DASHBOARD SUMMARY =========="
        )

        report = ReportService.get_dashboard_summary(
            self.db
        )

        print(
            f"\nTotal Products  : "
            f"{report['total_products']}"
        )

        print(
            f"Total Customers : "
            f"{report['total_customers']}"
        )

        print(
            f"Total Orders    : "
            f"{report['total_orders']}"
        )

        print(
            f"Total Revenue   : "
            f"{report['total_revenue']}"
        )

        print(
            f"Total Paid      : "
            f"{report['total_paid']}"
        )

    # ==================================================
    # SALES REPORT
    # ==================================================

    def sales_report(self):

        print(
            "\n========== SALES REPORT =========="
        )

        report = ReportService.get_sales_report(
            self.db
        )

        print(
            f"\nTotal Orders       : "
            f"{report['total_orders']}"
        )

        print(
            f"Total Sales        : "
            f"{report['total_sales']}"
        )

        print(
            f"Average Order Value: "
            f"{report['average_order_value']}"
        )

    # ==================================================
    # ORDER STATUS REPORT
    # ==================================================

    def order_status_report(self):

        print(
            "\n========== ORDER STATUS REPORT =========="
        )

        reports = ReportService.get_order_status_report(
            self.db
        )

        if not reports:

            print(
                "\nNo order data available."
            )

            return

        print("\n" + "-" * 45)

        print(
            f"{'Status':<25}"
            f"{'Orders':<15}"
        )

        print("-" * 45)

        for report in reports:

            print(
                f"{report['status']:<25}"
                f"{report['order_count']:<15}"
            )

        print("-" * 45)

    # ==================================================
    # LOW STOCK REPORT
    # ==================================================

    def low_stock_report(self):

        print(
            "\n========== LOW STOCK REPORT =========="
        )

        threshold_input = input(
            "Stock threshold [5]: "
        ).strip()

        threshold = (
            int(threshold_input)
            if threshold_input
            else 5
        )

        products = ReportService.get_low_stock_report(
            self.db,
            threshold
        )

        if not products:

            print(
                "\nNo low-stock products found."
            )

            return

        print("\n" + "-" * 65)

        print(
            f"{'ID':<8}"
            f"{'Product':<35}"
            f"{'Stock':<15}"
        )

        print("-" * 65)

        for product in products:

            print(
                f"{product.id:<8}"
                f"{product.name[:33]:<35}"
                f"{product.quantity:<15}"
            )

        print("-" * 65)

    # ==================================================
    # OUT OF STOCK
    # ==================================================

    def out_of_stock_products(self):

        print(
            "\n========== OUT OF STOCK PRODUCTS =========="
        )

        products = ReportService.get_out_of_stock_products(
            self.db
        )

        if not products:

            print(
                "\nNo out-of-stock products."
            )

            return

        print("\n" + "-" * 65)

        print(
            f"{'ID':<8}"
            f"{'Product':<35}"
            f"{'Stock':<15}"
        )

        print("-" * 65)

        for product in products:

            print(
                f"{product.id:<8}"
                f"{product.name[:33]:<35}"
                f"{product.quantity:<15}"
            )

        print("-" * 65)

    # ==================================================
    # BEST SELLING PRODUCTS
    # ==================================================

    def best_selling_products(self):

        print(
            "\n========== BEST SELLING PRODUCTS =========="
        )

        limit_input = input(
            "Number of products [10]: "
        ).strip()

        limit = (
            int(limit_input)
            if limit_input
            else 10
        )

        products = ReportService.get_best_selling_products(
            self.db,
            limit
        )

        if not products:

            print(
                "\nNo sales data available."
            )

            return

        print("\n" + "-" * 70)

        print(
            f"{'Product ID':<15}"
            f"{'Product Name':<35}"
            f"{'Quantity Sold':<20}"
        )

        print("-" * 70)

        for product in products:

            print(
                f"{product['product_id']:<15}"
                f"{product['product_name'][:33]:<35}"
                f"{product['total_quantity_sold']:<20}"
            )

        print("-" * 70)

    # ==================================================
    # CUSTOMER PURCHASE REPORT
    # ==================================================

    def customer_purchase_report(self):

        print(
            "\n========== CUSTOMER PURCHASE REPORT =========="
        )

        customers = (
            ReportService.get_customer_purchase_report(
                self.db
            )
        )

        if not customers:

            print(
                "\nNo customer purchase data available."
            )

            return

        print("\n" + "-" * 95)

        print(
            f"{'ID':<8}"
            f"{'Customer':<25}"
            f"{'Email':<30}"
            f"{'Orders':<12}"
            f"{'Total Spent':<20}"
        )

        print("-" * 95)

        for customer in customers:

            print(
                f"{customer['customer_id']:<8}"
                f"{customer['customer_name'][:23]:<25}"
                f"{customer['email'][:28]:<30}"
                f"{customer['total_orders']:<12}"
                f"{customer['total_spent']:<20}"
            )

        print("-" * 95)

    # ==================================================
    # SHIPPING REPORT
    # ==================================================

    def shipping_report(self):

        print(
            "\n========== SHIPPING REPORT =========="
        )

        reports = ReportService.get_shipping_report(
            self.db
        )

        if not reports:

            print(
                "\nNo shipping data available."
            )

            return

        print("\n" + "-" * 50)

        print(
            f"{'Status':<25}"
            f"{'Shipments':<15}"
        )

        print("-" * 50)

        for report in reports:

            print(
                f"{report['status']:<25}"
                f"{report['shipment_count']:<15}"
            )

        print("-" * 50)

    # ==================================================
    # PAYMENT REPORT
    # ==================================================

    def payment_report(self):

        print(
            "\n========== PAYMENT REPORT =========="
        )

        reports = ReportService.get_payment_report(
            self.db
        )

        if not reports:

            print(
                "\nNo payment data available."
            )

            return

        print("\n" + "-" * 75)

        print(
            f"{'Status':<20}"
            f"{'Payments':<15}"
            f"{'Total Amount':<25}"
        )

        print("-" * 75)

        for report in reports:

            print(
                f"{report['status']:<20}"
                f"{report['payment_count']:<15}"
                f"{report['total_amount']:<25}"
            )

        print("-" * 75)