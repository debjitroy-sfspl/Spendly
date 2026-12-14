from datetime import date
from decimal import Decimal
from uuid import uuid4, UUID

from src.domain.entities.income import Income
from src.ports.repositories.income_repository import IncomeRepository


class AddIncome:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(
        self,
        user_id: UUID,
        amount: Decimal,
        income_date: date,
        source: str | None = None,
        note: str | None = None,
    ) -> Income:

        if amount <= 0:
            raise ValueError("Income amount must be greater than zero")

        income = Income(
            id=uuid4(),
            user_id=user_id,
            amount=amount,
            income_date=income_date,
            source=source,
            note=note,
        )

        return self.income_repository.create(income)