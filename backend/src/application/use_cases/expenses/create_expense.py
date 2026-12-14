from uuid import uuid4

from src.domain.entities.expense import Expense
from src.ports.repositories.expense_repository import ExpenseRepository


class CreateExpense:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        user_id,
        category_id,
        amount,
        expense_date,
        note=None,
    ) -> Expense:

        expense = Expense(
            id=uuid4(),
            user_id=user_id,
            category_id=category_id,
            amount=amount,
            expense_date=expense_date,
            note=note,
        )

        return self.repository.create(expense)