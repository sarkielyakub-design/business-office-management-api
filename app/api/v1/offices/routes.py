from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.office import (
    OfficeCreate,
    OfficeUpdate,
    OfficeResponse,
)

from app.services.office_service import OfficeService


router = APIRouter(
    prefix="/offices",
    tags=["Offices"],
)


@router.get(
    "/",
    response_model=list[OfficeResponse],
)
def list_offices(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("offices.view")
    ),
):
    return OfficeService.list_offices(db)


@router.get(
    "/{office_id}",
    response_model=OfficeResponse,
)
def get_office(
    office_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("offices.view")
    ),
):
    return OfficeService.get_office(
        db,
        office_id,
    )


@router.post(
    "/",
    response_model=OfficeResponse,
)
def create_office(
    request: OfficeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("offices.create")
    ),
):
    return OfficeService.create_office(
        db=db,
        name=request.name,
        code=request.code,
        country=request.country,
        state=request.state,
        city=request.city,
        address=request.address,
        phone=request.phone,
        email=request.email,
        is_head_office=request.is_head_office,
    )


@router.put(
    "/{office_id}",
    response_model=OfficeResponse,
)
def update_office(
    office_id: UUID,
    request: OfficeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("offices.update")
    ),
):
    return OfficeService.update_office(
        db=db,
        office_id=office_id,
        name=request.name,
        country=request.country,
        state=request.state,
        city=request.city,
        address=request.address,
        phone=request.phone,
        email=request.email,
        is_active=request.is_active,
        is_head_office=request.is_head_office,
    )


@router.delete(
    "/{office_id}",
)
def delete_office(
    office_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("offices.delete")
    ),
):
    return OfficeService.delete_office(
        db=db,
        office_id=office_id,
    )