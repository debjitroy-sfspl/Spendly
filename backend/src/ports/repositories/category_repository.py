from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.category import Category


class CategoryRepository(ABC):

    @abstractmethod
    def create(self, category: Category) -> Category:
        pass

    @abstractmethod
    def get_by_id(self, category_id: UUID, user_id: UUID) -> Category | None:
        pass

    @abstractmethod
    def get_all_by_user(self, user_id: UUID) -> list[Category]:
        pass

    @abstractmethod
    def update(self, category: Category) -> Category | None:
        pass

    @abstractmethod
    def delete(self, category_id: UUID, user_id: UUID) -> bool:
        pass