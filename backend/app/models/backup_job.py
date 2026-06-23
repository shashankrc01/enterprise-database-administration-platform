from sqlalchemy import (
    Column,
    Integer,
    String,
    BigInteger,
    ForeignKey
)

from app.db.database import Base


class BackupJob(Base):

    __tablename__ = "backup_jobs"

    id = Column(
        Integer,
        primary_key=True
    )

    database_id = Column(
        Integer,
        ForeignKey(
            "database_registry.id"
        )
    )

    backup_type = Column(
        String(50)
    )

    backup_path = Column(
        String(500)
    )

    backup_size = Column(
        BigInteger
    )

    status = Column(
        String(50)
    )