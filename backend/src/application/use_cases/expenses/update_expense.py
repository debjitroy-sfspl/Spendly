from uuid import UUID

from src.domain.entities.expense import Expense
from src.ports.repositories.expense_repository import ExpenseRepository


class UpdateExpense:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        expense_id: UUID,
        user_id: UUID,
        category_id: UUID,
        amount,
        expense_date,
        note=None,
    ) -> Expense | None:

        expense = Expense(
            id=expense_id,
            user_id=user_id,
            category_id=category_id,
            amount=amount,
            expense_date=expense_date,
            note=note,
        )

        return self.repository.update(expense)