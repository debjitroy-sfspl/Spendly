from uuid import UUID

from src.domain.entities.income import Income
from src.ports.repositories.income_repository import IncomeRepository


class GetIncomeById:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(
        self,
        income_id: UUID,
        user_id: UUID,
    ) -> Income | None:

        return self.income_repository.get_by_id(
            income_id,
            user_id,
        )