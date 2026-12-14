from datetime import date
from uuid import UUID

from src.domain.entities.balance_adjustment import BalanceAdjustment
from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)


class GetUserBalanceAdjustments:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(self, user_id: UUID) -> list[BalanceAdjustment]:
        return self.repository.get_all_by_user(user_id)


class GetBalanceAdjustmentsByDateRange:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[BalanceAdjustment]:

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date")

        return self.repository.get_by_date_range(
            user_id,
            start_date,
            end_date,
        )