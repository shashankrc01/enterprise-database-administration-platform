import os

from sqlalchemy.orm import Session

from app.models.backup_job import (
    BackupJob
)

from app.models.database_registry import (
    DatabaseRegistry
)

from app.backups.postgres_backup import (
    PostgreSQLBackup
)
from app.backups.postgres_restore import (
    PostgreSQLRestore
)

from app.models.backup_job import (
    BackupJob
)
from app.services.audit_log_service import (
    AuditLogService
)
class BackupService:

    @staticmethod
    def create_backup(
        db: Session,
        database_id: int
    ):

        database = (
            db.query(DatabaseRegistry)
            .filter(
                DatabaseRegistry.id == database_id
            )
            .first()
        )

        if not database:

            return None

        backup_path = (
            PostgreSQLBackup.create_backup(
                database_name=database.db_name,
                host=database.host,
                port=database.port,
                username=database.username,
                password=database.encrypted_password
            )
        )

        backup_size = (
            os.path.getsize(
                backup_path
            )
        )

        job = BackupJob(
            database_id=database.id,
            backup_type="FULL",
            backup_path=backup_path,
            backup_size=backup_size,
            status="SUCCESS"
        )

        db.add(job)

        db.commit()

        db.refresh(job)
        AuditLogService.log_action(
            db,
            username="system",
            action="CREATE_BACKUP",
            details=(
                f"Database: "
                f"{database.db_name}"
            )
        )

        return {
            "database": database.db_name,
            "backup_file": backup_path,
            "size_bytes": backup_size,
            "status": "SUCCESS"
        }
    
    @staticmethod
    def get_backups(
        db: Session
    ):

        return (
            db.query(
                BackupJob
            )
            .order_by(
                BackupJob.id.desc()
            )
            .all()
        )
    
    @staticmethod
    def get_backup_by_id(
        db: Session,
        backup_id: int
    ):

        return (
            db.query(
                BackupJob
            )
            .filter(
                BackupJob.id == backup_id
            )
            .first()
        )
    
    @staticmethod
    def get_database_backups(
        db: Session,
        database_id: int
    ):

        return (
            db.query(
                BackupJob
            )
            .filter(
                BackupJob.database_id
                == database_id
            )
            .order_by(
                BackupJob.id.desc()
            )
            .all()
        )
    @staticmethod
    def restore_backup(
        db: Session,
        backup_id: int
    ):

        backup = (
            db.query(BackupJob)
            .filter(
                BackupJob.id == backup_id
            )
            .first()
        )

        if not backup:

            return None

        PostgreSQLRestore.restore_backup(
            database_name="edap_restore_test",
            username="postgres",
            password="postgres123",
            backup_path=backup.backup_path
        )

        AuditLogService.log_action(
            db,
            username="system",
            action="RESTORE_BACKUP",
            details=f"Backup ID: {backup.id}"
        )

        return {
            "backup_id": backup.id,
            "status": "RESTORED",
            "target_database": "edap_restore_test"
        }
    
    @staticmethod
    def apply_retention_policy(
        db: Session,
        keep_last: int = 10
    ):

        backups = (
            db.query(BackupJob)
            .order_by(
                BackupJob.id.desc()
            )
            .all()
        )

        old_backups = backups[keep_last:]

        for backup in old_backups:

            try:

                if os.path.exists(
                    backup.backup_path
                ):

                    os.remove(
                        backup.backup_path
                    )

            except Exception:

                pass

            db.delete(backup)

        db.commit()
            
