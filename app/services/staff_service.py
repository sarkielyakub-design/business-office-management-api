from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.staff import Staff
from app.models.user import User
from app.repositories.staff_repository import StaffRepository
from app.schemas.staff import StaffCreate, StaffUpdate


class StaffService:

    @staticmethod
    def list_staff(db: Session):
        return StaffRepository.get_all(db)

    @staticmethod
    def get_staff(
        db: Session,
        staff_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Staff not found",
            )

        return staff

    @staticmethod
    def create_staff(
        db: Session,
        request: StaffCreate,
    ):
        if request.email:
            existing = StaffRepository.get_by_email(
                db,
                request.email,
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Staff email already exists",
                )

        if request.phone:
            existing = StaffRepository.get_by_phone(
                db,
                request.phone,
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Staff phone already exists",
                )

        staff_number = StaffService.generate_staff_number(db)

        staff = Staff(
            staff_number=staff_number,
            first_name=request.first_name,
            middle_name=request.middle_name,
            last_name=request.last_name,
            gender=request.gender,
            date_of_birth=request.date_of_birth,
            email=request.email,
            phone=request.phone,
            address=request.address,
            employment_type=request.employment_type,
            employment_status=request.employment_status,
            hire_date=request.hire_date,
            office_id=request.office_id,
            department_id=request.department_id,
            user_id=request.user_id,
        )

        return StaffRepository.create(
            db,
            staff,
        )

    @staticmethod
    def update_staff(
        db: Session,
        staff_id: UUID,
        request: StaffUpdate,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Staff not found",
            )

        update_data = request.model_dump(
            exclude_unset=True
        )

        if "email" in update_data and update_data["email"]:
            existing = StaffRepository.get_by_email(
                db,
                update_data["email"],
            )

            if existing and existing.id != staff.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Staff email already exists",
                )

        if "phone" in update_data and update_data["phone"]:
            existing = StaffRepository.get_by_phone(
                db,
                update_data["phone"],
            )

            if existing and existing.id != staff.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Staff phone already exists",
                )

        for field, value in update_data.items():
            setattr(staff, field, value)

        return StaffRepository.update(
            db,
            staff,
        )

    @staticmethod
    def delete_staff(
        db: Session,
        staff_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Staff not found",
            )

        return StaffRepository.delete(
            db,
            staff,
        )

    @staticmethod
    def assign_user(
        db: Session,
        staff_id: UUID,
        user_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Staff not found",
            )

        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        existing_staff = (
            db.query(Staff)
            .filter(
                Staff.user_id == user_id,
                Staff.id != staff.id,
            )
            .first()
        )

        if existing_staff:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User is already assigned to another staff member",
            )

        staff.user_id = user_id

        return StaffRepository.update(
            db,
            staff,
        )

    @staticmethod
    def get_by_office(
        db: Session,
        office_id: UUID,
    ):
        return StaffRepository.get_by_office(
            db,
            office_id,
        )

    @staticmethod
    def get_by_department(
        db: Session,
        department_id: UUID,
    ):
        return StaffRepository.get_by_department(
            db,
            department_id,
        )

    @staticmethod
    def generate_staff_number(db: Session):
        last_staff = (
            db.query(Staff)
            .order_by(Staff.created_at.desc())
            .first()
        )

        if not last_staff:
            return "STF-000001"

        try:
            last_number = int(
                last_staff.staff_number.split("-")[-1]
            )
        except (ValueError, AttributeError):
            last_number = 0

        return f"STF-{last_number + 1:06d}"