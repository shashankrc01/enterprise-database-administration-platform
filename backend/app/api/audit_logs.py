from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.api.dependencies import (
    get_current_user
)

from app.models.user import User

from app.schemas.audit_log import (
    AuditLogResponse
)

from app.services.audit_log_service import (
    AuditLogService
)

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)


@router.get(
    "",
    response_model=list[AuditLogResponse]
)
def get_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return AuditLogService.get_logs(
        db
    )