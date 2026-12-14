from uuid import UUID

from src.domain.entities.expense import Expense
from src.ports.repositories.expense_repository import ExpenseRepository


class GetExpenseById:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        expense_id: UUID,
        user_id: UUID,
    ) -> Expense | None:
        return self.repository.get_by_id(expense_id, user_id)