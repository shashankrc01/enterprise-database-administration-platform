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

from app.schemas.database_registry import (
    DatabaseCreate,
    DatabaseResponse
)

from app.services.database_registry_service import (
    DatabaseRegistryService
)
from app.services.backup_service import (
    BackupService
)
router = APIRouter(
    prefix="/databases",
    tags=["Database Registry"]
)

@router.post(
    "",
    response_model=DatabaseResponse
)
def create_database(
    database: DatabaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return (
        DatabaseRegistryService
        .create_database(
            db,
            database
        )
    )

@router.get(
    "",
    response_model=list[DatabaseResponse]
)
def get_databases(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return (
        DatabaseRegistryService
        .get_databases(db)
    )

@router.get(
    "/{database_id}",
    response_model=DatabaseResponse
)
def get_database(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    database = (
        DatabaseRegistryService
        .get_database_by_id(
            db,
            database_id
        )
    )

    if not database:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return database

@router.delete(
    "/{database_id}"
)
def delete_database(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    database = (
        DatabaseRegistryService
        .delete_database(
            db,
            database_id
        )
    )

    if not database:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return {
        "message": "Database deleted"
    }


@router.post(
    "/{database_id}/health-check"
)
def health_check(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = (
        DatabaseRegistryService
        .health_check(
            db,
            database_id
        )
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return result

@router.post(
    "/{database_id}/metrics"
)
def get_metrics(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = (
        DatabaseRegistryService
        .get_metrics(
            db,
            database_id
        )
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return result

@router.post(
    "/{database_id}/backup"
)
def create_backup(
    database_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = (
        BackupService.create_backup(
            db,
            database_id
        )
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return result