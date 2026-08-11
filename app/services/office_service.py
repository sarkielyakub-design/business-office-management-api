from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.office import Office
from app.repositories.office_repository import OfficeRepository


class OfficeService:

    @staticmethod
    def list_offices(db: Session):
        return OfficeRepository.get_all(db).all()

    @staticmethod
    def get_office(db: Session, office_id: UUID):
        office = OfficeRepository.get_by_id(db, office_id)

        if not office:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Office not found",
            )

        return office

    @staticmethod
    def create_office(
        db: Session,
        name: str,
        code: str,
        country: str,
        state: str | None,
        city: str | None,
        address: str,
        phone: str | None,
        email: str | None,
        is_head_office: bool,
    ):

        if OfficeRepository.get_by_name(db, name):
            raise HTTPException(
                status_code=400,
                detail="Office name already exists",
            )

        if OfficeRepository.get_by_code(db, code):
            raise HTTPException(
                status_code=400,
                detail="Office code already exists",
            )

        if is_head_office:
            head_office = OfficeRepository.get_head_office(db)

            if head_office:
                raise HTTPException(
                    status_code=400,
                    detail="Head office already exists",
                )

        office = Office(
            name=name,
            code=code.upper(),
            country=country,
            state=state,
            city=city,
            address=address,
            phone=phone,
            email=email,
            is_head_office=is_head_office,
            is_active=True,
        )

        return OfficeRepository.create(db, office)

    @staticmethod
    def update_office(
        db: Session,
        office_id: UUID,
        **kwargs,
    ):
        office = OfficeRepository.get_by_id(db, office_id)

        if not office:
            raise HTTPException(
                status_code=404,
                detail="Office not found",
            )

        if kwargs.get("name"):
            existing = OfficeRepository.get_by_name(
                db,
                kwargs["name"],
            )

            if existing and existing.id != office.id:
                raise HTTPException(
                    status_code=400,
                    detail="Office name already exists",
                )

            office.name = kwargs["name"]

        if kwargs.get("country") is not None:
            office.country = kwargs["country"]

        if kwargs.get("state") is not None:
            office.state = kwargs["state"]

        if kwargs.get("city") is not None:
            office.city = kwargs["city"]

        if kwargs.get("address") is not None:
            office.address = kwargs["address"]

        if kwargs.get("phone") is not None:
            office.phone = kwargs["phone"]

        if kwargs.get("email") is not None:
            office.email = kwargs["email"]

        if kwargs.get("is_active") is not None:
            office.is_active = kwargs["is_active"]

        if kwargs.get("is_head_office") is True:

            current_head = OfficeRepository.get_head_office(db)

            if current_head and current_head.id != office.id:
                raise HTTPException(
                    status_code=400,
                    detail="Another head office already exists",
                )

            office.is_head_office = True

        elif kwargs.get("is_head_office") is False:
            office.is_head_office = False

        return OfficeRepository.update(db, office)

    @staticmethod
    def delete_office(
        db: Session,
        office_id: UUID,
    ):
        office = OfficeRepository.get_by_id(db, office_id)

        if not office:
            raise HTTPException(
                status_code=404,
                detail="Office not found",
            )

        if office.is_head_office:
            raise HTTPException(
                status_code=400,
                detail="Head office cannot be deleted",
            )

        OfficeRepository.delete(db, office)

        return {
            "message": "Office deleted successfully"
        }