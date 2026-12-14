from uuid import UUID

from src.domain.entities.balance_adjustment import BalanceAdjustment
from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)


class GetBalanceAdjustmentById:

    def __init__(self, repository: BalanceAdjustmentRepository):
        self.repository = repository

    def execute(
        self,
        adjustment_id: UUID,
        user_id: UUID,
    ) -> BalanceAdjustment | None:
        return self.repository.get_by_id(adjustment_id, user_id)