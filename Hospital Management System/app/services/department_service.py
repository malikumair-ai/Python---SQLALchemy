from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.department import Department

class DepartmentService:
    @staticmethod
    def create_department(db: Session, name: str, description: str | None = None,) -> Department:
        department = Department(name=name, description=description,)
        db.add(department)
        db.commit()
        db.refresh(department)
        return department

    @staticmethod
    def get_department(db: Session, department_id: int,) -> Department | None:
        statement = select(Department).where(
            Department.id == department_id
        )
        return db.scalar(statement)

    @staticmethod
    def get_all_departments(db: Session,) -> list[Department]:
        statement = select(Department).order_by(Department.id)
        return list(db.scalars(statement).all())

    @staticmethod
    def update_department(db: Session, department_id: int, name: str | None = None, description: str | None = None,) -> Department | None:
        department = db.get(Department, department_id)
        if not department:
            return None

        if name is not None:
            department.name = name

        if description is not None:
            department.description = description

        db.commit()
        db.refresh(department)
        return department

    @staticmethod
    def delete_department(db: Session, department_id: int,) -> bool:
        department = db.get(Department, department_id)
        if not department:
            return False

        db.delete(department)
        db.commit()
        return True