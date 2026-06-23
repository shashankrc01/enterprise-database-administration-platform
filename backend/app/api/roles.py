from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.schemas.role import (
    RoleCreate,
    RoleResponse
)

from app.services.role_service import (
    RoleService
)

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post(
    "",
    response_model=RoleResponse
)
def create_role(
    role: RoleCreate,
    db: Session = Depends(get_db)
):

    created_role = RoleService.create_role(
        db,
        role.name
    )

    if created_role is None:

        raise HTTPException(
            status_code=409,
            detail="Role already exists"
        )

    return created_role


@router.get(
    "",
    response_model=list[RoleResponse]
)
def get_roles(
    db: Session = Depends(get_db)
):

    return RoleService.get_roles(db)

@router.get(
    "/{role_id}",
    response_model=RoleResponse
)
def get_role_by_id(
    role_id: int,
    db: Session = Depends(get_db)
):

    role = RoleService.get_role_by_id(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return role

@router.delete(
    "/{role_id}"
)
def delete_role(
    role_id: int,
    db: Session = Depends(get_db)
):

    role = RoleService.delete_role(
        db,
        role_id
    )

    if not role:

        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return {
        "message": "Role deleted"
    }