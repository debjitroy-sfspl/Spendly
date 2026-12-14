
from sqlalchemy.exc import IntegrityError
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.adapters.persistence.category_model import CategoryModel
from src.domain.entities.category import Category
from src.ports.repositories.category_repository import CategoryRepository


class SQLAlchemyCategoryRepository(CategoryRepository):

    def __init__(self, session: Session):
        self.session = session

    @staticmethod
    def _to_entity(category_model: CategoryModel) -> Category:
        return Category(
            id=UUID(category_model.id),
            user_id=UUID(category_model.user_id),
            name=category_model.name,
            description=category_model.description,
            created_at=category_model.created_at,
        )

    def create(self, category: Category) -> Category:
        category_model = CategoryModel(
            id=str(category.id),
            user_id=str(category.user_id),
            name=category.name,
            description=category.description,
        )

        self.session.add(category_model)

        try:
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise

        self.session.refresh(category_model)
        return self._to_entity(category_model)

    def get_by_id(self, category_id: UUID, user_id: UUID) -> Category | None:
        statement = select(CategoryModel).where(
            CategoryModel.id == str(category_id),
            CategoryModel.user_id == str(user_id),
        )

        category_model = self.session.scalar(statement)

        if category_model is None:
            return None

        return self._to_entity(category_model)

    def get_all_by_user(self, user_id: UUID) -> list[Category]:
        statement = (
            select(CategoryModel)
            .where(CategoryModel.user_id == str(user_id))
            .order_by(CategoryModel.name)
        )

        category_models = self.session.scalars(statement).all()

        return [
            self._to_entity(category_model)
            for category_model in category_models
        ]

    def update(self, category: Category) -> Category | None:
        statement = select(CategoryModel).where(
            CategoryModel.id == str(category.id),
            CategoryModel.user_id == str(category.user_id),
        )

        category_model = self.session.scalar(statement)

        if category_model is None:
            return None

        category_model.name = category.name
        category_model.description = category.description

        self.session.commit()
        self.session.refresh(category_model)

        return self._to_entity(category_model)

    def delete(self, category_id: UUID, user_id: UUID) -> bool:
        statement = select(CategoryModel).where(
            CategoryModel.id == str(category_id),
            CategoryModel.user_id == str(user_id),
        )
        category_model = self.session.scalar(statement)

        if category_model is None:
            return False

        self.session.delete(category_model)

        try:
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise

        return True