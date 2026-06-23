from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import (
    OAuth2PasswordBearer
)

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.core.security import (
    decode_access_token
)

from app.services.user_service import (
    UserService
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/token"
) 


def get_current_user(
    token: str = Depends(
        oauth2_scheme
    ),
    db: Session = Depends(
        get_db
    )
):

    payload = decode_access_token(
        token
    )

    if payload is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    user_id = payload.get(
        "sub"
    )

    user = (
        UserService.get_user_by_id(
            db,
            int(user_id)
        )
    )

    if not user:

        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user