from sqlalchemy.orm import Session

from app.models.role import Role


class RoleService:

    @staticmethod
    def create_role(
        db: Session,
        role_name: str
    ):

        existing_role = (
            db.query(Role)
            .filter(Role.name == role_name)
            .first()
        )

        if existing_role:
            return None

        role = Role(
            name=role_name
        )

        db.add(role)

        db.commit()

        db.refresh(role)

        return role

    @staticmethod
    def get_roles(
        db: Session
    ):

        return db.query(Role).all()
    
    @staticmethod
    def get_role_by_id(
        db: Session,
        role_id: int
    ):

        return (
            db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )
    
    @staticmethod
    def delete_role(
        db: Session,
        role_id: int
    ):

        role = (
            db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )

        if role:

            db.delete(role)

            db.commit()

        return role