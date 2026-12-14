
from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.budget import Budget
from src.ports.repositories.budget_repository import BudgetRepository
from src.adapters.persistence.budget_model import BudgetModel


class SQLAlchemyBudgetRepository(BudgetRepository):

    def __init__(self, db: Session):
        self.db = db

    def _to_entity(self, model: BudgetModel) -> Budget:
        return Budget(
            id=UUID(model.id),
            user_id=UUID(model.user_id),
            category_id=UUID(model.category_id),
            monthly_limit=model.monthly_limit,
            month=model.month,
            year=model.year,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def create(self, budget: Budget) -> Budget:
        model = BudgetModel(
            id=str(budget.id),
            user_id=str(budget.user_id),
            category_id=str(budget.category_id),
            monthly_limit=budget.monthly_limit,
            month=budget.month,
            year=budget.year,
        )

        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)

        return self._to_entity(model)

    def get_by_id(self, budget_id: UUID, user_id: UUID) -> Budget | None:
        model = self.db.query(BudgetModel).filter(
            BudgetModel.id == str(budget_id),
            BudgetModel.user_id == str(user_id),
        ).first()

        return self._to_entity(model) if model else None

    def get_all_by_user(
        self,
        user_id: UUID,
        month: int,
        year: int,
    ) -> list[Budget]:
        models = self.db.query(BudgetModel).filter(
            BudgetModel.user_id == str(user_id),
            BudgetModel.month == month,
            BudgetModel.year == year,
        ).all()

        return [self._to_entity(model) for model in models]

    def update(self, budget: Budget) -> Budget:
        model = self.db.query(BudgetModel).filter(
            BudgetModel.id == str(budget.id),
            BudgetModel.user_id == str(budget.user_id),
        ).first()

        if not model:
            return None

        model.category_id = str(budget.category_id)
        model.monthly_limit = budget.monthly_limit
        model.month = budget.month
        model.year = budget.year

        self.db.commit()
        self.db.refresh(model)

        return self._to_entity(model)

    def delete(self, budget_id: UUID, user_id: UUID) -> bool:
        model = self.db.query(BudgetModel).filter(
            BudgetModel.id == str(budget_id),
            BudgetModel.user_id == str(user_id),
        ).first()

        if not model:
            return False

        self.db.delete(model)
        self.db.commit()

        return True
