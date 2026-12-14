from uuid import uuid4, UUID

from src.domain.entities.category import Category
from src.ports.repositories.category_repository import CategoryRepository


class CreateCategory:

    def __init__(self, category_repository: CategoryRepository):
        self.category_repository = category_repository

    def execute(self, user_id: UUID, name: str, description: str | None = None) -> Category:

        category = Category(
            id=uuid4(),
            user_id=user_id,
            name=name,
            description=description,
        )

        return self.category_repository.create(category)