from sqlalchemy import text

from app.database.base import Base
from app.database.connection import engine
from app.database.session import SessionLocal

# Import all models so SQLAlchemy registers all tables.
from app.models import (
    Customer,
    Vehicle,
    Rental,
    Payment,
    Maintenance,
)

from app.cli.menu import main_menu


def create_tables() -> None:
    """Create all database tables."""

    Base.metadata.create_all(bind=engine)

    print("Database tables are ready.")


def test_database_connection() -> None:
    """Test the PostgreSQL database connection."""

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        print("Database connection successful.")

    except Exception as error:
        print("Database connection failed.")
        print(f"Error: {error}")

        raise


def main() -> None:
    """Application entry point."""

    print("=" * 55)
    print("       VEHICLE RENTAL MANAGEMENT SYSTEM")
    print("=" * 55)

    # Test database connection.
    test_database_connection()

    # Create tables if they do not already exist.
    create_tables()

    # Create database session.
    db = SessionLocal()

    try:
        # Start CLI application.
        main_menu(db)

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")

    finally:
        db.close()

        print("\nDatabase session closed.")


if __name__ == "__main__":
    main()