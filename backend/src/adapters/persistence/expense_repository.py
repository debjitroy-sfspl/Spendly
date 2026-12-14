from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.expense import Expense
from src.ports.repositories.expense_repository import ExpenseRepository
from src.adapters.persistence.expense_model import ExpenseModel


class SQLAlchemyExpenseRepository(ExpenseRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, expense: Expense) -> Expense:
        db_expense = ExpenseModel(
            id=str(expense.id),
            user_id=str(expense.user_id),
            category_id=str(expense.category_id),
            amount=expense.amount,
            expense_date=expense.expense_date,
            note=expense.note,
        )

        self.db.add(db_expense)
        self.db.commit()
        self.db.refresh(db_expense)

        return self._to_entity(db_expense)

    def get_by_id(self, expense_id: UUID, user_id: UUID) -> Expense | None:
        db_expense = (
            self.db.query(ExpenseModel)
            .filter(
                ExpenseModel.id == str(expense_id),
                ExpenseModel.user_id == str(user_id),
            )
            .first()
        )

        return self._to_entity(db_expense) if db_expense else None

    def get_all_by_user(self, user_id: UUID) -> list[Expense]:
        db_expenses = (
            self.db.query(ExpenseModel)
            .filter(ExpenseModel.user_id == str(user_id))
            .order_by(ExpenseModel.expense_date.desc())
            .all()
        )

        return [self._to_entity(expense) for expense in db_expenses]

    def update(self, expense: Expense) -> Expense | None:
        db_expense = (
            self.db.query(ExpenseModel)
            .filter(
                ExpenseModel.id == str(expense.id),
                ExpenseModel.user_id == str(expense.user_id),
            )
            .first()
        )

        if not db_expense:
            return None

        db_expense.category_id = str(expense.category_id)
        db_expense.amount = expense.amount
        db_expense.expense_date = expense.expense_date
        db_expense.note = expense.note

        self.db.commit()
        self.db.refresh(db_expense)

        return self._to_entity(db_expense)

    def delete(self, expense_id: UUID, user_id: UUID) -> bool:
        db_expense = (
            self.db.query(ExpenseModel)
            .filter(
                ExpenseModel.id == str(expense_id),
                ExpenseModel.user_id == str(user_id),
            )
            .first()
        )

        if not db_expense:
            return False

        self.db.delete(db_expense)
        self.db.commit()

        return True

    @staticmethod
    def _to_entity(model: ExpenseModel) -> Expense:
        return Expense(
            id=UUID(model.id),
            user_id=UUID(model.user_id),
            category_id=UUID(model.category_id),
            amount=model.amount,
            expense_date=model.expense_date,
            note=model.note,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )