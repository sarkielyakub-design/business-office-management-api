from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.department import Department
from app.models.office import Office
from app.repositories.department_repository import DepartmentRepository


class DepartmentService:

    @staticmethod
    def list_departments(db: Session):
        return DepartmentRepository.get_all(db).all()

    @staticmethod
    def list_by_office(
        db: Session,
        office_id: UUID,
    ):
        office = db.query(Office).filter(
            Office.id == office_id
        ).first()

        if not office:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Office not found",
            )

        return DepartmentRepository.get_by_office(
            db,
            office_id,
        ).all()

    @staticmethod
    def get_department(
        db: Session,
        department_id: UUID,
    ):
        department = DepartmentRepository.get_by_id(
            db,
            department_id,
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found",
            )

        return department

    @staticmethod
    def create_department(
        db: Session,
        office_id: UUID,
        name: str,
        description: str | None,
    ):
        office = db.query(Office).filter(
            Office.id == office_id
        ).first()

        if not office:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Office not found",
            )

        existing = DepartmentRepository.get_by_name(
            db,
            office_id,
            name,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Department already exists in this office",
            )

        department = Department(
            office_id=office_id,
            name=name,
            description=description,
            is_active=True,
        )

        return DepartmentRepository.create(
            db,
            department,
        )

    @staticmethod
    def update_department(
        db: Session,
        department_id: UUID,
        name: str | None,
        description: str | None,
        is_active: bool | None,
    ):
        department = DepartmentRepository.get_by_id(
            db,
            department_id,
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found",
            )

        if name:

            existing = DepartmentRepository.get_by_name(
                db,
                department.office_id,
                name,
            )

            if existing and existing.id != department.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Department already exists in this office",
                )

            department.name = name

        if description is not None:
            department.description = description

        if is_active is not None:
            department.is_active = is_active

        return DepartmentRepository.update(
            db,
            department,
        )

    @staticmethod
    def delete_department(
        db: Session,
        department_id: UUID,
    ):
        department = DepartmentRepository.get_by_id(
            db,
            department_id,
        )

        if not department:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Department not found",
            )

        # Future validation:
        # Prevent deletion if staff belong to this department.

        DepartmentRepository.delete(
            db,
            department,
        )

        return {
            "message": "Department deleted successfully"
        }