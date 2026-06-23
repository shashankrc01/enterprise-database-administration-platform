from sqlalchemy.orm import Session

from app.models.user import User

from app.core.security import (
    hash_password
)


class UserService:

    @staticmethod
    def create_user(
        db: Session,
        username: str,
        email: str,
        password: str,
        role_id: int
    ):

        existing_user = (
            db.query(User)
            .filter(
                User.username == username
            )
            .first()
        )

        if existing_user:
            return None

        user = User(
            username=username,
            email=email,
            password_hash=hash_password(
                password
            ),
            role_id=role_id
        )

        db.add(user)

        db.commit()

        db.refresh(user)

        return user

    @staticmethod
    def get_users(
        db: Session
    ):

        return db.query(User).all()
    
    @staticmethod
    def get_user_by_username(
        db,
        username: str
    ):

        return (
            db.query(User)
            .filter(
                User.username == username
            )
            .first()
        )


    @staticmethod
    def get_user_by_id(
        db,
        user_id: int
    ):

        return (
            db.query(User)
            .filter(
                User.id == user_id
            )
            .first()
        )