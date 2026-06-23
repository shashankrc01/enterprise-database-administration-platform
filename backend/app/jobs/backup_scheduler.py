from app.db.session import SessionLocal

from app.services.backup_service import (
    BackupService
)

from app.models.database_registry import (
    DatabaseRegistry
)


def run_scheduled_backups():

    db = SessionLocal()

    try:

        databases = (
            db.query(
                DatabaseRegistry
            ).all()
        )

        for database in databases:

            try:

                BackupService.create_backup(
                    db,
                    database.id
                )

                BackupService.apply_retention_policy(
                    db,
                    keep_last=10
                )

                print(
                    f"Backup completed for "
                    f"{database.db_name}"
                )

            except Exception as e:

                print(
                    f"Backup failed for "
                    f"{database.db_name}: {e}"
                )

    finally:

        db.close()