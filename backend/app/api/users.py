from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.schemas.user import (
    UserCreate,
    UserResponse
)

from app.services.user_service import (
    UserService
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "",
    response_model=UserResponse
)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    created_user = (
        UserService.create_user(
            db,
            user.username,
            user.email,
            user.password,
            user.role_id
        )
    )

    if created_user is None:

        raise HTTPException(
            status_code=409,
            detail="User already exists"
        )

    return created_user


@router.get(
    "",
    response_model=list[UserResponse]
)
def get_users(
    db: Session = Depends(get_db)
):

    return UserService.get_users(
        db
    )