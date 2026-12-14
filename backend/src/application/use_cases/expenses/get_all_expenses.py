from uuid import UUID

from src.domain.entities.expense import Expense
from src.ports.repositories.expense_repository import ExpenseRepository


class GetAllExpenses:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, user_id: UUID) -> list[Expense]:
        return self.repository.get_all_by_user(user_id)