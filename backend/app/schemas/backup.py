from pydantic import BaseModel


class BackupResponse(BaseModel):

    id: int

    database_id: int

    backup_type: str

    backup_path: str

    backup_size: int

    status: str

    class Config:
        from_attributes = True