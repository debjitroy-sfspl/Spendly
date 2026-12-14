from uuid import UUID

from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)


class DeleteBalanceAdjustment:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(
        self,
        adjustment_id: UUID,
        user_id: UUID,
    ) -> bool:
        return self.repository.delete(adjustment_id, user_id)