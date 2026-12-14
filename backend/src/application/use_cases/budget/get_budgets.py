
class GetBudgets:
    def __init__(self, budget_repository):
        self.budget_repository = budget_repository

    def execute(self, user_id, month, year):
        return self.budget_repository.get_all_by_user(
            user_id, month, year
        )
