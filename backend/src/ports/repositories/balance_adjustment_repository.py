from abc import ABC, abstractmethod
from datetime import date
from uuid import UUID

from src.domain.entities.balance_adjustment import BalanceAdjustment


class BalanceAdjustmentRepository(ABC):

    @abstractmethod
    def create(self, adjustment: BalanceAdjustment) -> BalanceAdjustment:
        pass

    @abstractmethod
    def get_by_id(
        self,
        adjustment_id: UUID,
        user_id: UUID,
    ) -> BalanceAdjustment | None:
        pass

    @abstractmethod
    def get_all_by_user(self, user_id: UUID) -> list[BalanceAdjustment]:
        pass

    @abstractmethod
    def get_by_date_range(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[BalanceAdjustment]:
        pass

    @abstractmethod
    def update(self, adjustment: BalanceAdjustment) -> BalanceAdjustment | None:
        pass

    @abstractmethod
    def delete(self, adjustment_id: UUID, user_id: UUID) -> bool:
        pass