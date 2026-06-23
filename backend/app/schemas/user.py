from pydantic import (
    BaseModel,
    EmailStr,
    Field
)


class UserCreate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=8
    )

    role_id: int


class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    role_id: int

    class Config:
        from_attributes = True

class CurrentUserResponse(
    BaseModel
):

    id: int
    username: str
    email: str
    role_id: int

    class Config:
        from_attributes = True