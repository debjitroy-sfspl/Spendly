
from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.budget import Budget


class BudgetRepository(ABC):

    @abstractmethod
    def create(self, budget: Budget) -> Budget:
        pass

    @abstractmethod
    def get_by_id(self, budget_id: UUID, user_id: UUID) -> Budget | None:
        pass

    @abstractmethod
    def get_all_by_user(self, user_id: UUID, month: int, year: int) -> list[Budget]:
        pass

    @abstractmethod
    def update(self, budget: Budget) -> Budget:
        pass

    @abstractmethod
    def delete(self, budget_id: UUID, user_id: UUID) -> bool:
        pass
