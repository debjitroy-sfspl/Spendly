from uuid import UUID

from src.domain.entities.category import Category
from src.ports.repositories.category_repository import CategoryRepository


class GetAllCategories:

    def __init__(self, category_repository: CategoryRepository):
        self.category_repository = category_repository

    def execute(self, user_id: UUID) -> list[Category]:
        return self.category_repository.get_all_by_user(
            user_id=user_id
        )