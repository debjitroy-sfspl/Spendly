
from uuid import uuid4
from src.domain.entities.budget import Budget


class CreateBudget:
    def __init__(self, budget_repository):
        self.budget_repository = budget_repository

    def execute(self, user_id, category_id, monthly_limit, month, year):
        budget = Budget(
            id=uuid4(),
            user_id=user_id,
            category_id=category_id,
            monthly_limit=monthly_limit,
            month=month,
            year=year,
        )

        return self.budget_repository.create(budget)
