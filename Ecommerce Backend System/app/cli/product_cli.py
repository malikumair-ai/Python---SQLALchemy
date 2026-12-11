from decimal import Decimal, InvalidOperation

from app.schemas.product import ProductCreate, ProductUpdate
from app.services.product_service import ProductService


class ProductCLI:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n")
            print("=" * 45)
            print("       PRODUCT MANAGEMENT")
            print("=" * 45)

            print("1. Add Product")
            print("2. View Product")
            print("3. View All Products")
            print("4. Search Product")
            print("5. Update Product")
            print("6. Delete Product")
            print("7. Increase Stock")
            print("8. Decrease Stock")
            print("9. Low Stock Report")
            print("10. Back")

            print("-" * 45)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.add_product()

                elif choice == "2":
                    self.view_product()

                elif choice == "3":
                    self.view_all_products()

                elif choice == "4":
                    self.search_products()

                elif choice == "5":
                    self.update_product()

                elif choice == "6":
                    self.delete_product()

                elif choice == "7":
                    self.increase_stock()

                elif choice == "8":
                    self.decrease_stock()

                elif choice == "9":
                    self.low_stock_report()

                elif choice == "10":
                    break

                else:
                    print("\nInvalid choice.")

            except ValueError as error:
                print(f"\nError: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")

    # ==================================================
    # ADD PRODUCT
    # ==================================================

    def add_product(self):

        print("\n========== ADD PRODUCT ==========")

        name = input("Product Name: ").strip()

        details = input(
            "Product Details: "
        ).strip()

        price_input = input(
            "Product Price: "
        ).strip()

        quantity_input = input(
            "Initial Quantity: "
        ).strip()

        try:
            price = Decimal(price_input)
            quantity = int(quantity_input)

        except (InvalidOperation, ValueError):
            print(
                "\nInvalid price or quantity."
            )
            return

        product_data = ProductCreate(
            name=name,
            details=details or None,
            price=price,
            quantity=quantity,
        )

        product = ProductService.create_product(
            self.db,
            product_data
        )

        print("\nProduct created successfully!")
        self.display_product(product)

    # ==================================================
    # VIEW PRODUCT
    # ==================================================

    def view_product(self):

        print("\n========== VIEW PRODUCT ==========")

        product_id = int(
            input("Product ID: ").strip()
        )

        product = ProductService.get_product(
            self.db,
            product_id
        )

        if not product:
            print("\nProduct not found.")
            return

        self.display_product(product)

    # ==================================================
    # VIEW ALL PRODUCTS
    # ==================================================

    def view_all_products(self):

        print("\n========== ALL PRODUCTS ==========")

        products = ProductService.get_all_products(
            self.db
        )

        if not products:
            print("\nNo products found.")
            return

        self.display_products(products)

    # ==================================================
    # SEARCH PRODUCTS
    # ==================================================

    def search_products(self):

        print("\n========== SEARCH PRODUCT ==========")

        search_term = input(
            "Enter product name: "
        ).strip()

        products = ProductService.search_products(
            self.db,
            search_term
        )

        if not products:
            print("\nNo matching products found.")
            return

        self.display_products(products)

    # ==================================================
    # UPDATE PRODUCT
    # ==================================================

    def update_product(self):

        print("\n========== UPDATE PRODUCT ==========")

        product_id = int(
            input("Product ID: ").strip()
        )

        product = ProductService.get_product(
            self.db,
            product_id
        )

        if not product:
            print("\nProduct not found.")
            return

        print("\nPress Enter to keep the current value.")

        name = input(
            f"Name [{product.name}]: "
        ).strip()

        details = input(
            f"Details [{product.details or 'None'}]: "
        ).strip()

        price_input = input(
            f"Price [{product.price}]: "
        ).strip()

        quantity_input = input(
            f"Quantity [{product.quantity}]: "
        ).strip()

        update_data = {}

        if name:
            update_data["name"] = name

        if details:
            update_data["details"] = details

        if price_input:

            try:
                update_data["price"] = Decimal(
                    price_input
                )

            except InvalidOperation:
                print("\nInvalid price.")
                return

        if quantity_input:

            try:
                update_data["quantity"] = int(
                    quantity_input
                )

            except ValueError:
                print("\nInvalid quantity.")
                return

        if not update_data:
            print("\nNo changes made.")
            return

        product_data = ProductUpdate(
            **update_data
        )

        updated_product = ProductService.update_product(
            self.db,
            product_id,
            product_data
        )

        print("\nProduct updated successfully!")
        self.display_product(updated_product)

    # ==================================================
    # DELETE PRODUCT
    # ==================================================

    def delete_product(self):

        print("\n========== DELETE PRODUCT ==========")

        product_id = int(
            input("Product ID: ").strip()
        )

        product = ProductService.get_product(
            self.db,
            product_id
        )

        if not product:
            print("\nProduct not found.")
            return

        self.display_product(product)

        confirmation = input(
            "\nAre you sure you want to delete this product? [Y/N]: "
        ).strip().lower()

        if confirmation != "y":
            print("\nDeletion cancelled.")
            return

        try:
            deleted = ProductService.delete_product(
                self.db,
                product_id
            )

            if deleted:
                print(
                    "\nProduct deleted successfully!"
                )

            else:
                print("\nProduct not found.")

        except Exception as error:
            print(f"\nError: {error}")

    # ==================================================
    # INCREASE STOCK
    # ==================================================

    def increase_stock(self):

        print("\n========== INCREASE STOCK ==========")

        product_id = int(
            input("Product ID: ").strip()
        )

        quantity = int(
            input("Quantity to add: ").strip()
        )

        product = ProductService.increase_stock(
            self.db,
            product_id,
            quantity
        )

        if not product:
            print("\nProduct not found.")
            return

        print("\nStock updated successfully!")
        print(
            f"Product: {product.name}"
        )
        print(
            f"Current Stock: {product.quantity}"
        )

    # ==================================================
    # DECREASE STOCK
    # ==================================================

    def decrease_stock(self):

        print("\n========== DECREASE STOCK ==========")

        product_id = int(
            input("Product ID: ").strip()
        )

        quantity = int(
            input("Quantity to remove: ").strip()
        )

        product = ProductService.decrease_stock(
            self.db,
            product_id,
            quantity
        )

        if not product:
            print("\nProduct not found.")
            return

        print("\nStock updated successfully!")
        print(
            f"Product: {product.name}"
        )
        print(
            f"Current Stock: {product.quantity}"
        )

    # ==================================================
    # LOW STOCK REPORT
    # ==================================================

    def low_stock_report(self):

        print("\n========== LOW STOCK REPORT ==========")

        threshold_input = input(
            "Stock threshold [5]: "
        ).strip()

        threshold = (
            int(threshold_input)
            if threshold_input
            else 5
        )

        products = ProductService.get_low_stock_products(
            self.db,
            threshold
        )

        if not products:
            print(
                "\nNo low-stock products found."
            )
            return

        self.display_products(products)

    # ==================================================
    # DISPLAY SINGLE PRODUCT
    # ==================================================

    @staticmethod
    def display_product(product):

        print("\n----------------------------------------")
        print(f"ID       : {product.id}")
        print(f"Name     : {product.name}")
        print(f"Details  : {product.details or 'N/A'}")
        print(f"Price    : {product.price}")
        print(f"Quantity : {product.quantity}")
        print("----------------------------------------")

    # ==================================================
    # DISPLAY MULTIPLE PRODUCTS
    # ==================================================

    @staticmethod
    def display_products(products):

        print(
            "\n"
            + "-" * 85
        )

        print(
            f"{'ID':<6}"
            f"{'Name':<25}"
            f"{'Price':<15}"
            f"{'Quantity':<12}"
            f"{'Details':<20}"
        )

        print("-" * 85)

        for product in products:

            details = (
                product.details or "N/A"
            )

            if len(details) > 18:
                details = details[:18] + ".."

            print(
                f"{product.id:<6}"
                f"{product.name[:23]:<25}"
                f"{str(product.price):<15}"
                f"{product.quantity:<12}"
                f"{details:<20}"
            )

        print("-" * 85)