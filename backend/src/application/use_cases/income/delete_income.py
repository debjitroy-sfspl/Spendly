from uuid import UUID

from src.ports.repositories.income_repository import IncomeRepository


class DeleteIncome:

    def __init__(self, income_repository: IncomeRepository):
        self.income_repository = income_repository

    def execute(
        self,
        income_id: UUID,
        user_id: UUID,
    ) -> bool:

        return self.income_repository.delete(
            income_id,
            user_id,
        )