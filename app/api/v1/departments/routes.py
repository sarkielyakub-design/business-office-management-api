from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.department import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse,
)

from app.services.department_service import DepartmentService


router = APIRouter(
    prefix="/departments",
    tags=["Departments"],
)


@router.get(
    "/",
    response_model=list[DepartmentResponse],
)
def list_departments(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.view")
    ),
):
    return DepartmentService.list_departments(db)


@router.get(
    "/office/{office_id}",
    response_model=list[DepartmentResponse],
)
def list_departments_by_office(
    office_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.view")
    ),
):
    return DepartmentService.list_by_office(
        db,
        office_id,
    )


@router.get(
    "/{department_id}",
    response_model=DepartmentResponse,
)
def get_department(
    department_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.view")
    ),
):
    return DepartmentService.get_department(
        db,
        department_id,
    )


@router.post(
    "/",
    response_model=DepartmentResponse,
)
def create_department(
    request: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.create")
    ),
):
    return DepartmentService.create_department(
        db=db,
        office_id=request.office_id,
        name=request.name,
        description=request.description,
    )


@router.put(
    "/{department_id}",
    response_model=DepartmentResponse,
)
def update_department(
    department_id: UUID,
    request: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.update")
    ),
):
    return DepartmentService.update_department(
        db=db,
        department_id=department_id,
        name=request.name,
        description=request.description,
        is_active=request.is_active,
    )


@router.delete(
    "/{department_id}",
)
def delete_department(
    department_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("departments.delete")
    ),
):
    return DepartmentService.delete_department(
        db=db,
        department_id=department_id,
    )