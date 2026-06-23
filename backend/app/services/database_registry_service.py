from sqlalchemy.orm import Session

from app.models.database_registry import (
    DatabaseRegistry
)
from app.integrations.postgres.client import (
    PostgreSQLClient
)
from app.services.audit_log_service import (
    AuditLogService
)
class DatabaseRegistryService:

    @staticmethod
    def create_database(
        db: Session,
        data
    ):

        database = DatabaseRegistry(
            db_name=data.db_name,
            db_type=data.db_type,
            host=data.host,
            port=data.port,
            username=data.username,
            encrypted_password=data.encrypted_password
        )

        db.add(database)

        db.commit()

        db.refresh(database)

        AuditLogService.log_action(
            db,
            username="system",
            action="CREATE_DATABASE",
            details=database.db_name
        )

        return database

    @staticmethod
    def get_databases(
        db: Session
    ):

        return (
            db.query(
                DatabaseRegistry
            ).all()
        )

    @staticmethod
    def get_database_by_id(
        db: Session,
        database_id: int
    ):

        return (
            db.query(DatabaseRegistry)
            .filter(
                DatabaseRegistry.id == database_id
            )
            .first()
        )

    @staticmethod
    def delete_database(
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

        if database:

            AuditLogService.log_action(
                db,
                username="system",
                action="DELETE_DATABASE",
                details=database.db_name
            )

            db.delete(database)

            db.commit()

        return database
    @staticmethod
    def health_check(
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

        success = (
            PostgreSQLClient.test_connection(
                host=database.host,
                port=database.port,
                database=database.db_name,
                username=database.username,
                password=database.encrypted_password
            )
        )

        return {
            "database": database.db_name,
            "status": (
                "ONLINE"
                if success
                else "OFFLINE"
            )
        }
    @staticmethod
    def get_metrics(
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

        metrics = (
            PostgreSQLClient.get_metrics(
                host=database.host,
                port=database.port,
                database=database.db_name,
                username=database.username,
                password=database.encrypted_password
            )
        )

        return {
            "database": database.db_name,
            **metrics
        }