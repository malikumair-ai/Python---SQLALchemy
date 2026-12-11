from app.database.connection import SessionLocal
from app.cli.menu import MainMenu


def main():
    """
    Application entry point.
    """

    print("\n")
    print("=" * 60)
    print("        E-COMMERCE BACKEND MANAGEMENT SYSTEM")
    print("=" * 60)

    db = SessionLocal()

    try:
        menu = MainMenu(db)
        menu.run()

    except KeyboardInterrupt:

        print(
            "\n\nApplication interrupted by user."
        )

    except Exception as error:

        print(
            f"\nApplication error: {error}"
        )

    finally:

        db.close()

        print(
            "\nDatabase connection closed."
        )

        print(
            "Thank you for using the system!"
        )


if __name__ == "__main__":
    main()