from datetime import date
from decimal import Decimal
from uuid import UUID

from src.domain.entities.balance_adjustment import BalanceAdjustment
from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)


class UpdateBalanceAdjustment:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(
        self,
        adjustment_id: UUID,
        user_id: UUID,
        amount: Decimal,
        adjustment_date: date,
        note: str | None = None,
    ) -> BalanceAdjustment | None:

        if amount <= 0:
            raise ValueError("Adjustment amount must be greater than zero")

        existing_adjustment = self.repository.get_by_id(
            adjustment_id,
            user_id,
        )

        if not existing_adjustment:
            return None

        existing_adjustment.amount = amount
        existing_adjustment.adjustment_date = adjustment_date
        existing_adjustment.note = note

        return self.repository.update(existing_adjustment)