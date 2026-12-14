from uuid import UUID

from src.domain.entities.category import Category
from src.ports.repositories.category_repository import CategoryRepository


class UpdateCategory:

    def __init__(self, category_repository: CategoryRepository):
        self.category_repository = category_repository

    def execute(
        self,
        category_id: UUID,
        user_id: UUID,
        name: str,
        description: str | None = None,
    ) -> Category | None:

        category = Category(
            id=category_id,
            user_id=user_id,
            name=name,
            description=description,
        )

        return self.category_repository.update(category)