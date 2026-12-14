
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.domain.entities.user import User
from src.ports.repositories.user_repository import UserRepository
from src.adapters.persistence.user_model import UserModel


class SQLAlchemyUserRepository(UserRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        user_model = UserModel(
            id=str(user.id),
            full_name=user.full_name,
            email=user.email,
            hashed_password=user.hashed_password,
            monthly_earning=user.monthly_earning,
            is_active=user.is_active,
        )

        self.db.add(user_model)
        self.db.commit()
        self.db.refresh(user_model)

        return self._to_entity(user_model)

    def get_by_email(self, email: str) -> User | None:
        statement = select(UserModel).where(UserModel.email == email)
        user_model = self.db.execute(statement).scalar_one_or_none()

        if user_model is None:
            return None

        return self._to_entity(user_model)

    def get_by_id(self, user_id: UUID) -> User | None:
        statement = select(UserModel).where(
            UserModel.id == str(user_id)
        )
        user_model = self.db.execute(statement).scalar_one_or_none()

        if user_model is None:
            return None

        return self._to_entity(user_model)

    @staticmethod
    def _to_entity(user_model: UserModel) -> User:
        return User(
            id=UUID(user_model.id),
            full_name=user_model.full_name,
            email=user_model.email,
            hashed_password=user_model.hashed_password,
            monthly_earning=user_model.monthly_earning,
            is_active=user_model.is_active,
            created_at=user_model.created_at,
        )
