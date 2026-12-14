from abc import ABC, abstractmethod
from datetime import date
from uuid import UUID

from src.domain.entities.income import Income


class IncomeRepository(ABC):

    @abstractmethod
    def create(self, income: Income) -> Income:
        pass

    @abstractmethod
    def get_by_id(
        self,
        income_id: UUID,
        user_id: UUID,
    ) -> Income | None:
        pass

    @abstractmethod
    def get_all_by_user(
        self,
        user_id: UUID,
    ) -> list[Income]:
        pass

    @abstractmethod
    def get_by_date_range(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[Income]:
        pass

    @abstractmethod
    def update(self, income: Income) -> Income | None:
        pass

    @abstractmethod
    def delete(
        self,
        income_id: UUID,
        user_id: UUID,
    ) -> bool:
        pass