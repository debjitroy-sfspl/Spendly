from datetime import date
from decimal import Decimal
from uuid import UUID

from src.domain.entities.income import Income
from src.ports.repositories.income_repository import IncomeRepository


class UpdateIncome:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(
        self,
        income_id: UUID,
        user_id: UUID,
        amount: Decimal,
        income_date: date,
        source: str | None = None,
        note: str | None = None,
    ) -> Income | None:

        if amount <= 0:
            raise ValueError("Income amount must be greater than zero")

        existing_income = self.income_repository.get_by_id(
            income_id,
            user_id,
        )

        if not existing_income:
            return None

        existing_income.amount = amount
        existing_income.income_date = income_date
        existing_income.source = source
        existing_income.note = note

        return self.income_repository.update(existing_income)