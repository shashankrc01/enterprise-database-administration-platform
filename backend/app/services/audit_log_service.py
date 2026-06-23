from sqlalchemy.orm import Session

from app.models.audit_log import (
    AuditLog
)


class AuditLogService:

    @staticmethod
    def log_action(
        db: Session,
        username: str,
        action: str,
        details: str = ""
    ):

        log = AuditLog(
            username=username,
            action=action,
            details=details
        )

        db.add(log)

        db.commit()

        db.refresh(log)

        return log

    @staticmethod
    def get_logs(
        db: Session
    ):

        return (
            db.query(AuditLog)
            .order_by(
                AuditLog.id.desc()
            )
            .all()
        )