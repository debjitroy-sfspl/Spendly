from uuid import UUID

from src.ports.repositories.category_repository import CategoryRepository


class DeleteCategory:

    def __init__(self, category_repository: CategoryRepository):
        self.category_repository = category_repository

    def execute(self, category_id: UUID, user_id: UUID) -> bool:
        return self.category_repository.delete(
            category_id=category_id,
            user_id=user_id,
        )