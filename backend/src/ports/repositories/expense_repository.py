from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.expense import Expense


class ExpenseRepository(ABC):

    @abstractmethod
    def create(self, expense: Expense) -> Expense:
        pass

    @abstractmethod
    def get_by_id(self, expense_id: UUID, user_id: UUID) -> Expense | None:
        pass

    @abstractmethod
    def get_all_by_user(self, user_id: UUID) -> list[Expense]:
        pass

    @abstractmethod
    def update(self, expense: Expense) -> Expense | None:
        pass

    @abstractmethod
    def delete(self, expense_id: UUID, user_id: UUID) -> bool:
        pass