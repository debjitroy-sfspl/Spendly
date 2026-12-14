
class UpdateBudget:
    def __init__(self, budget_repository):
        self.budget_repository = budget_repository

    def execute(self, budget):
        return self.budget_repository.update(budget)
