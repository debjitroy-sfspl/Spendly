from datetime import date
from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.balance_adjustment import BalanceAdjustment
from src.ports.repositories.balance_adjustment_repository import (
    BalanceAdjustmentRepository,
)
from src.adapters.persistence.balance_adjustment_model import (
    BalanceAdjustmentModel,
)


class SQLAlchemyBalanceAdjustmentRepository(BalanceAdjustmentRepository):

    def __init__(self, session: Session):
        self.session = session

    def _to_entity(self, model: BalanceAdjustmentModel) -> BalanceAdjustment:
        return BalanceAdjustment(
            id=UUID(model.id),
            user_id=UUID(model.user_id),
            amount=model.amount,
            adjustment_date=model.adjustment_date,
            note=model.note,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def create(self, adjustment: BalanceAdjustment) -> BalanceAdjustment:
        model = BalanceAdjustmentModel(
            id=str(adjustment.id),
            user_id=str(adjustment.user_id),
            amount=adjustment.amount,
            adjustment_date=adjustment.adjustment_date,
            note=adjustment.note,
        )

        self.session.add(model)
        self.session.commit()
        self.session.refresh(model)

        return self._to_entity(model)

    def get_by_id(
        self,
        adjustment_id: UUID,
        user_id: UUID,
    ) -> BalanceAdjustment | None:
        model = (
            self.session.query(BalanceAdjustmentModel)
            .filter(
                BalanceAdjustmentModel.id == str(adjustment_id),
                BalanceAdjustmentModel.user_id == str(user_id),
            )
            .first()
        )

        return self._to_entity(model) if model else None

    def get_all_by_user(self, user_id: UUID) -> list[BalanceAdjustment]:
        models = (
            self.session.query(BalanceAdjustmentModel)
            .filter(BalanceAdjustmentModel.user_id == str(user_id))
            .order_by(BalanceAdjustmentModel.adjustment_date.desc())
            .all()
        )

        return [self._to_entity(model) for model in models]

    def get_by_date_range(
        self,
        user_id: UUID,
        start_date: date,
        end_date: date,
    ) -> list[BalanceAdjustment]:
        models = (
            self.session.query(BalanceAdjustmentModel)
            .filter(
                BalanceAdjustmentModel.user_id == str(user_id),
                BalanceAdjustmentModel.adjustment_date >= start_date,
                BalanceAdjustmentModel.adjustment_date <= end_date,
            )
            .order_by(BalanceAdjustmentModel.adjustment_date.desc())
            .all()
        )

        return [self._to_entity(model) for model in models]

    def update(self, adjustment: BalanceAdjustment) -> BalanceAdjustment | None:
        model = (
            self.session.query(BalanceAdjustmentModel)
            .filter(
                BalanceAdjustmentModel.id == str(adjustment.id),
                BalanceAdjustmentModel.user_id == str(adjustment.user_id),
            )
            .first()
        )

        if not model:
            return None

        model.amount = adjustment.amount
        model.adjustment_date = adjustment.adjustment_date
        model.note = adjustment.note

        self.session.commit()
        self.session.refresh(model)

        return self._to_entity(model)

    def delete(self, adjustment_id: UUID, user_id: UUID) -> bool:
        model = (
            self.session.query(BalanceAdjustmentModel)
            .filter(
                BalanceAdjustmentModel.id == str(adjustment_id),
                BalanceAdjustmentModel.user_id == str(user_id),
            )
            .first()
        )

        if not model:
            return False

        self.session.delete(model)
        self.session.commit()

        return True