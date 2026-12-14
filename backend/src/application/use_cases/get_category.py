from uuid import UUID

from src.domain.entities.category import Category
from src.ports.repositories.category_repository import CategoryRepository


class GetCategory:

    def __init__(self, category_repository: CategoryRepository):
        self.category_repository = category_repository

    def execute(
        self,
        category_id: UUID,
        user_id: UUID,
    ) -> Category | None:

        return self.category_repository.get_by_id(
            category_id=category_id,
            user_id=user_id,
        )