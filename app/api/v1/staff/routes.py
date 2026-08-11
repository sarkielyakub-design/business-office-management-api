from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.staff import (
    StaffCreate,
    StaffUpdate,
    StaffResponse,
    AssignUserRequest,
)

from app.services.staff_service import StaffService


router = APIRouter(
    prefix="/staff",
    tags=["Staff"],
)


@router.get(
    "/",
    response_model=list[StaffResponse],
)
def list_staff(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.view")
    ),
):
    return StaffService.list_staff(db)


@router.get(
    "/{staff_id}",
    response_model=StaffResponse,
)
def get_staff(
    staff_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.view")
    ),
):
    return StaffService.get_staff(
        db,
        staff_id,
    )


@router.post(
    "/",
    response_model=StaffResponse,
    status_code=201,
)
def create_staff(
    request: StaffCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.create")
    ),
):
    return StaffService.create_staff(
        db,
        request,
    )


@router.put(
    "/{staff_id}",
    response_model=StaffResponse,
)
def update_staff(
    staff_id: UUID,
    request: StaffUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.update")
    ),
):
    return StaffService.update_staff(
        db,
        staff_id,
        request,
    )


@router.delete(
    "/{staff_id}",
)
def delete_staff(
    staff_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.delete")
    ),
):
    return StaffService.delete_staff(
        db,
        staff_id,
    )


@router.get(
    "/office/{office_id}",
    response_model=list[StaffResponse],
)
def get_staff_by_office(
    office_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.view")
    ),
):
    return StaffService.get_by_office(
        db,
        office_id,
    )


@router.get(
    "/department/{department_id}",
    response_model=list[StaffResponse],
)
def get_staff_by_department(
    department_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.view")
    ),
):
    return StaffService.get_by_department(
        db,
        department_id,
    )


@router.post(
    "/{staff_id}/assign-user",
    response_model=StaffResponse,
)
def assign_user(
    staff_id: UUID,
    request: AssignUserRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("staff.assign_user")
    ),
):
    return StaffService.assign_user(
        db=db,
        staff_id=staff_id,
        user_id=request.user_id,
    )