from datetime import date
from decimal import Decimal
from uuid import UUID, uuid4

from src.domain.entities.balance_adjustment import BalanceAdjustment
from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)


class AddBalanceAdjustment:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(
        self,
        user_id: UUID,
        amount: Decimal,
        adjustment_date: date,
        note: str | None = None,
    ) -> BalanceAdjustment:

        if amount <= 0:
            raise ValueError("Adjustment amount must be greater than zero")

        adjustment = BalanceAdjustment(
            id=uuid4(),
            user_id=user_id,
            amount=amount,
            adjustment_date=adjustment_date,
            note=note,
        )

        return self.repository.create(adjustment)