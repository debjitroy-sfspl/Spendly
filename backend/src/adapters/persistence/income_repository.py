from datetime import date
from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.income import Income
from src.adapters.persistence.income_model import IncomeModel


class SQLAlchemyIncomeRepository:

    def __init__(self, db: Session):
        self.db = db

    def _to_entity(self, model: IncomeModel) -> Income:
        return Income(
            id=UUID(model.id),
            user_id=UUID(model.user_id),
            amount=model.amount,
            income_date=model.income_date,
            source=model.source,
            note=model.note,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def create(self, income: Income) -> Income:
        model = IncomeModel(
            id=str(income.id),
            user_id=str(income.user_id),
            amount=income.amount,
            income_date=income.income_date,
            source=income.source,
            note=income.note,
        )

        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)

        return self._to_entity(model)

    def get_by_id(
        self,
        income_id: UUID,
        user_id: UUID,
    ) -> Income | None:
        model = (
            self.db.query(IncomeModel)
            .filter(
                IncomeModel.id == str(income_id),
                IncomeModel.user_id == str(user_id),
            )
            .first()
        )

        return self._to_entity(model) if model else None

    def get_all_by_user(self, user_id: UUID) -> list[Income]:
        models = (
            self.db.query(IncomeModel)
            .filter(IncomeModel.user_id == str(user_id))
            .order_by(IncomeModel.income_date.desc())
            .all()
        )

        return [self._to_entity(model) for model in models]

    def get_by_date_range(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[Income]:
        models = (
            self.db.query(IncomeModel)
            .filter(
                IncomeModel.user_id == str(user_id),
                IncomeModel.income_date >= start_date,
                IncomeModel.income_date <= end_date,
            )
            .order_by(IncomeModel.income_date.desc())
            .all()
        )

        return [self._to_entity(model) for model in models]

    def update(self, income: Income) -> Income | None:
        model = (
            self.db.query(IncomeModel)
            .filter(
                IncomeModel.id == str(income.id),
                IncomeModel.user_id == str(income.user_id),
            )
            .first()
        )

        if not model:
            return None

        model.amount = income.amount
        model.income_date = income.income_date
        model.source = income.source
        model.note = income.note

        self.db.commit()
        self.db.refresh(model)

        return self._to_entity(model)

    def delete(self, income_id: UUID, user_id: UUID) -> bool:
        model = (
            self.db.query(IncomeModel)
            .filter(
                IncomeModel.id == str(income_id),
                IncomeModel.user_id == str(user_id),
            )
            .first()
        )

        if not model:
            return False

        self.db.delete(model)
        self.db.commit()

        return True