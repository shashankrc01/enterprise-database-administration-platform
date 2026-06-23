from pydantic import BaseModel


class DatabaseCreate(BaseModel):

    db_name: str
    db_type: str
    host: str
    port: int
    username: str
    encrypted_password: str


class DatabaseResponse(BaseModel):

    id: int
    db_name: str
    db_type: str
    host: str
    port: int
    username: str
    status: str

    class Config:
        from_attributes = True