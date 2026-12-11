from decimal import Decimal
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

class ProductService:
    @staticmethod
    def create_product(
        db: Session,
        product_data: ProductCreate
    ) -> Product:

        product = Product(
            name=product_data.name,
            details=product_data.details,
            price=product_data.price,
            quantity=product_data.quantity,
        )

        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def get_product(
        db: Session,
        product_id: int
    ) -> Product | None:

        statement = select(Product).where(
            Product.id == product_id
        )

        return db.scalar(statement)

    @staticmethod
    def get_all_products(
        db: Session
    ) -> list[Product]:

        statement = select(Product).order_by(Product.id)

        return list(db.scalars(statement).all())

    @staticmethod
    def search_products(
        db: Session,
        name: str
    ) -> list[Product]:

        statement = (
            select(Product)
            .where(Product.name.ilike(f"%{name}%"))
            .order_by(Product.id)
        )

        return list(db.scalars(statement).all())

    @staticmethod
    def update_product(
        db: Session,
        product_id: int,
        product_data: ProductUpdate
    ) -> Product | None:

        product = ProductService.get_product(
            db,
            product_id
        )

        if not product:
            return None

        update_data = product_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(product, field, value)

        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete_product(
        db: Session,
        product_id: int
    ) -> bool:

        product = ProductService.get_product(
            db,
            product_id
        )

        if not product:
            return False

        db.delete(product)
        db.commit()
        return True

    @staticmethod
    def increase_stock(
        db: Session,
        product_id: int,
        quantity: int
    ) -> Product | None:

        if quantity <= 0:
            raise ValueError(
                "Stock quantity must be greater than zero."
            )

        product = ProductService.get_product(
            db,
            product_id
        )

        if not product:
            return None

        product.quantity += quantity

        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def decrease_stock(
        db: Session,
        product_id: int,
        quantity: int
    ) -> Product | None:

        if quantity <= 0:
            raise ValueError(
                "Stock quantity must be greater than zero."
            )

        product = ProductService.get_product(
            db,
            product_id
        )

        if not product:
            return None

        if product.quantity < quantity:
            raise ValueError(
                f"Insufficient stock. "
                f"Available: {product.quantity}, "
                f"Requested: {quantity}"
            )

        product.quantity -= quantity

        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def get_low_stock_products(
        db: Session,
        threshold: int = 5
    ) -> list[Product]:

        if threshold < 0:
            raise ValueError(
                "Threshold cannot be negative."
            )

        statement = (
            select(Product)
            .where(Product.quantity <= threshold)
            .order_by(Product.quantity)
        )

        return list(db.scalars(statement).all())