from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.api.dependencies import (
    get_current_user
)

from app.models.user import User

from app.schemas.backup import (
    BackupResponse
)

from app.services.backup_service import (
    BackupService
)

router = APIRouter(
    prefix="/backups",
    tags=["Backups"]
)

@router.get(
    "",
    response_model=list[BackupResponse]
)
def get_backups(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return (
        BackupService
        .get_backups(db)
    )

@router.get(
    "/{backup_id}",
    response_model=BackupResponse
)
def get_backup(
    backup_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    backup = (
        BackupService
        .get_backup_by_id(
            db,
            backup_id
        )
    )

    if not backup:

        raise HTTPException(
            status_code=404,
            detail="Backup not found"
        )

    return backup

@router.get(
    "/database/{database_id}",
    response_model=list[BackupResponse]
)
def get_database_backups(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return (
        BackupService
        .get_database_backups(
            db,
            database_id
        )
    )
@router.post(
    "/{backup_id}/restore"
)
def restore_backup(
    backup_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = (
        BackupService.restore_backup(
            db,
            backup_id
        )
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Backup not found"
        )

    return result
