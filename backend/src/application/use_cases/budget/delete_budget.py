
class DeleteBudget:
    def __init__(self, budget_repository):
        self.budget_repository = budget_repository

    def execute(self, budget_id, user_id):
        return self.budget_repository.delete(budget_id, user_id)
