from datetime import date
from uuid import UUID

from src.domain.entities.income import Income
from src.ports.repositories.income_repository import IncomeRepository


class GetUserIncome:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(self, user_id: UUID) -> list[Income]:
        return self.income_repository.get_all_by_user(user_id)


class GetIncomeByDateRange:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[Income]:

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date")

        return self.income_repository.get_by_date_range(
            user_id,
            start_date,
            end_date,
        )