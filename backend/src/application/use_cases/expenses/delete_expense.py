from uuid import UUID

from src.ports.repositories.expense_repository import ExpenseRepository


class DeleteExpense:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, expense_id: UUID, user_id: UUID) -> bool:
        return self.repository.delete(expense_id, user_id)