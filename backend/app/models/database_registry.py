from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.db.database import Base


class DatabaseRegistry(Base):

    __tablename__ = "database_registry"

    id = Column(
        Integer,
        primary_key=True
    )

    db_name = Column(
        String(100),
        nullable=False
    )

    db_type = Column(
        String(50),
        nullable=False
    )

    host = Column(
        String(255),
        nullable=False
    )

    port = Column(
        Integer,
        nullable=False
    )

    username = Column(
        String(100),
        nullable=False
    )

    encrypted_password = Column(
        String(500),
        nullable=False
    )

    status = Column(
        String(50),
        default="ACTIVE"
    )